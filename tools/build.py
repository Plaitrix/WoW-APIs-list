#!/usr/bin/env python3
"""Build the Markdown reference from two clients' API docs (Retail and Forever).

Usage:
  python tools/build.py <path-to-Blizzard_APIDocumentationGenerated> [--label "Retail 12.1.7 (71401)"]
  python tools/build.py <path-to>/SavedVariables/APIDump.lua      (a dump made in game with tools/APIDump)

Reads data/forever-status.json for what has been confirmed in WoW Forever
via the in-game /api command, and writes:
  INDEX.md, FUNCTIONS.md, EVENTS.md, systems/*.md, widgets/*.md, data/api.json
Needs only Python 3. The Lua files are parsed as data, never executed.
"""
import argparse, json, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TOKEN = re.compile(r"""
    (?P<ws>\s+|--\[\[.*?\]\]|--[^\n]*) |
    (?P<str>"(?:\\.|[^"\\])*") |
    (?P<num>-?0x[0-9A-Fa-f]+|-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?) |
    (?P<name>[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*) |
    (?P<op>[{}=,;\[\]():]) |
    (?P<arith>[-+*/])
""", re.X | re.S)

def tokenize(text):
    pos = 0
    while pos < len(text):
        m = TOKEN.match(text, pos)
        if not m:
            raise ValueError(f"unexpected {text[pos:pos+30]!r}")
        pos = m.end()
        if m.lastgroup != "ws":
            yield m.lastgroup, m.group()

class TableParser:
    """Reads the plain Lua table literals in the doc files as data. Nothing is executed."""
    def __init__(self, text):
        self.toks = list(tokenize(text)); self.i = 0
    def peek(self, o=0):
        return self.toks[self.i + o] if self.i + o < len(self.toks) else (None, None)
    def take(self):
        t = self.toks[self.i]; self.i += 1; return t
    def value(self):
        v = self.atom()
        if self.peek()[0] == "arith":  # constant expressions are kept as text
            parts = [str(v)]
            while self.peek()[0] == "arith":
                parts.append(self.take()[1]); parts.append(str(self.atom()))
            return " ".join(parts)
        return v
    def atom(self):
        kind, v = self.take()
        if kind == "str": return bytes(v[1:-1], "utf-8").decode("unicode_escape").encode("latin-1").decode("utf-8")
        if kind == "num": return int(v, 16) if "x" in v.lower() else (float(v) if any(c in v for c in ".eE") else int(v))
        if kind == "name":
            return {"true": True, "false": False, "nil": None}.get(v, v)
        if v == "{": return self.table()
        raise ValueError(f"bad value {v!r}")
    def table(self):
        arr, obj = [], {}
        while True:
            kind, v = self.peek()
            if v == "}": self.take(); break
            if kind == "name" and self.peek(1)[1] == "=":
                self.take(); self.take(); obj[v] = self.value()
            elif v == "[":
                self.take(); k = self.value(); self.take(); self.take(); obj[k] = self.value()
            else:
                arr.append(self.value())
            if self.peek()[1] in (",", ";"): self.take()
        return obj if obj else arr
    def documents(self):
        out = []
        while self.i < len(self.toks):
            kind, v = self.take()
            if v == "local" and self.peek(1)[1] == "=":
                self.take(); self.take()
                if self.peek()[1] == "{":
                    self.take(); out.append(self.table())
        return out

def load_savedvars(path):
    """Read an APIDump SavedVariables file (tools/APIDump) written by the game."""
    text = open(path, encoding="utf-8").read()
    parser = TableParser(text[text.index("APIDumpDB"):])
    parser.take(); parser.take(); parser.take()  # APIDumpDB = {
    db = parser.table()
    return [d for d in db.get("systems", []) if isinstance(d, dict) and d.get("Type")], db.get("meta", {})

def load_docs(src):
    if os.path.isfile(src):
        return load_savedvars(src)[0]
    docs = []
    for fn in sorted(os.listdir(src)):
        if fn.endswith(".lua"):
            with open(os.path.join(src, fn), encoding="utf-8") as f:
                docs += [d for d in TableParser(f.read()).documents() if isinstance(d, dict) and d.get("Type")]
    return docs

def slug(name):
    return re.sub(r"[^A-Za-z0-9_]", "", name)

def args_str(items):
    if not items: return ""
    out = []
    for a in items:
        s = a["Name"]
        if a.get("Nilable"): s = f"[{s}]"
        out.append(s)
    return ", ".join(out)

def type_str(a):
    t = a.get("Type", "")
    if t == "table" and a.get("InnerType"): t = a["InnerType"] + "[]"
    elif a.get("Mixin"): t = a["Mixin"]
    return t + ("?" if a.get("Nilable") else "")

FLAG_LABELS = {
    "SecretReturns": "secret returns",
    "SecretInChatMessagingLockdown": "secret in chat lockdown",
    "SecretWhenUnitIdentityRestricted": "secret when unit identity restricted",
    "SecretWhenUnitStatsRestricted": "secret when unit stats restricted",
    "SecretWhenUnitAuraRestricted": "secret when aura restricted",
    "SecretWhenUnitSpellCastRestricted": "secret when spellcast restricted",
    "SecretWhenCooldownsRestricted": "secret when cooldowns restricted",
    "SecretReturnsForAspect": "secret for aspect",
    "IsProtectedFunction": "protected",
    "HasRestrictions": "restricted",
    "ReturnsNeverSecret": "never secret",
}

def flags(fn):
    out = []
    sa = fn.get("SecretArguments")
    if sa == "NotAllowed": out.append("no secret args")
    elif sa == "AllowedWhenTainted": out.append("secret args ok")
    for k, lbl in FLAG_LABELS.items():
        v = fn.get(k)
        if v:
            out.append(lbl if v is True else f"{lbl}: {v if not isinstance(v, list) else ', '.join(map(str, v))}")
    return out

FS = {}
YES, NO, DIFF = "✅", "❌", "⚠️"

def doc(items):
    """Documentation text on one line, control characters shown as escapes (\\n, \\t)."""
    return re.sub(r"[\x00-\x1f]", lambda m: repr(m.group())[1:-1], " ".join(map(str, items)))

def esc(s):
    return str(s).replace("|", "\\|").replace("\n", " ")

def sig(fn):
    part = lambda xs: [(x.get("Name"), x.get("Type"), x.get("InnerType"), bool(x.get("Nilable"))) for x in xs or []]
    return part(fn.get("Arguments")), part(fn.get("Returns"))

def sig_text(prefix, f):
    a = ", ".join(f"{x['Name']}: {type_str(x)}" for x in (f.get("Arguments") or []))
    r = ", ".join(f"{x['Name']}: {type_str(x)}" for x in (f.get("Returns") or []))
    return f"{prefix}{f['Name']}({a})" + (f" -> {r}" if r else "")

def render_fields(lines, fields):
    lines.append("| Field | Type | Notes |")
    lines.append("|---|---|---|")
    for f in fields:
        note = []
        if f.get("Default") is not None: note.append(f"default {f['Default']}")
        if f.get("EnumValue") is not None: note.append(f"= {f['EnumValue']}")
        if f.get("Documentation"): note.append(doc(f["Documentation"]))
        lines.append(f"| `{f['Name']}` | {esc(type_str(f))} | {esc('; '.join(map(str, note)))} |")

def merge(rt, ft, src):
    """Items of one kind from both clients: list of (name, retail_item, forever_item)."""
    r = {x["Name"]: x for x in (rt or {}).get(src) or []}
    f = {x["Name"]: x for x in (ft or {}).get(src) or []}
    return [(n, r.get(n), f.get(n)) for n in sorted(set(r) | set(f))]

def item_status(r, f, compare=None):
    """Returns (retail mark, forever mark)."""
    if r and f:
        return YES, (DIFF + " differs" if compare and compare(r) != compare(f) else YES)
    return (YES if r else NO), (YES if f else NO)

def system_status(rt, ft):
    if not ft: return NO + " missing"
    if not rt: return YES + " Forever only"
    for src, cmp in (("Functions", sig), ("Events", lambda e: [p["Name"] for p in e.get("Payload") or []]), ("Tables", None)):
        for n, r, f in merge(rt, ft, src):
            if not (r and f) or (cmp and cmp(r) != cmp(f)): return DIFF + " differs"
    return YES + " same"

def render_system(rt, ft, labels):
    t = rt or ft
    ns = t.get("Namespace")
    prefix = (ns + ".") if ns else ""
    L = [f"# {t['Name']}" + (f" (`{ns}`)" if ns else " (global functions)" if t.get("Functions") else ""), ""]
    L.append(f"- **Retail** ({labels['retail']}): " + ("✅ yes" if rt else "❌ not in Retail"))
    L.append(f"- **Forever** ({labels['forever']}): " + {"✅ same": "✅ yes, identical to Retail", "❌ missing": "❌ not in Forever",
              "✅ Forever only": "✅ yes (Forever only)", "⚠️ differs": "⚠️ yes, but differs from Retail (see marks below)"}[system_status(rt, ft)])
    if t.get("Environment") and t["Environment"] != "All": L.append(f"- **Environment:** {t['Environment']}")
    L += ["", "Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.", ""]
    fns = merge(rt, ft, "Functions")
    if fns:
        L += ["## Functions", "", "| Function | Returns | Retail | Forever | Flags |", "|---|---|---|---|---|"]
        for n, r, f in fns:
            x = r or f
            rm, fm = item_status(r, f, sig)
            call = f"{prefix}{n}({args_str(x.get('Arguments'))})"
            rets = ", ".join(y["Name"] for y in (x.get("Returns") or []))
            L.append(f"| `{call}` | {esc(rets)} | {rm} | {fm} | {esc(', '.join(flags(x)))} |")
        L += ["", "### Signatures", ""]
        for n, r, f in fns:
            x = r or f
            L.append(f"#### {prefix}{n}")
            if x.get("Documentation"): L.append("> " + doc(x["Documentation"]))
            L += ["```lua", sig_text(prefix, x), "```"]
            if r and f and sig(r) != sig(f):
                L += ["Forever signature differs:", "```lua", sig_text(prefix, f), "```"]
            elif not f: L.append("Not in Forever.")
            elif not r: L.append("Forever only (not in Retail).")
            fl = flags(x)
            if x.get("SecretArguments") == "AllowedWhenUntainted": fl.append("secret args only when untainted")
            if fl: L.append("Flags: " + ", ".join(fl))
            L.append("")
    evs = merge(rt, ft, "Events")
    if evs:
        L += ["## Events", "", "| Event | Payload | Retail | Forever | Notes |", "|---|---|---|---|---|"]
        for n, r, f in sorted(evs, key=lambda e: (e[1] or e[2])["LiteralName"]):
            e = r or f
            rm, fm = item_status(r, f, lambda v: [p["Name"] for p in v.get("Payload") or []])
            pl = ", ".join(p["Name"] + (" (never secret)" if p.get("NeverSecret") else "") for p in (e.get("Payload") or []))
            if r and f and fm != YES:
                pl += " · Forever: " + ", ".join(p["Name"] for p in (f.get("Payload") or []))
            note = []
            if e.get("SecretInChatMessagingLockdown"): note.append("secret in chat lockdown")
            if e.get("HasRestrictions"): note.append("restricted")
            if e.get("UniqueEvent"): note.append("unique")
            if e.get("CallbackEvent"): note.append("callback")
            L.append(f"| `{e['LiteralName']}` | {esc(pl)} | {rm} | {fm} | {esc(', '.join(note))} |")
        L.append("")
    tabs = merge(rt, ft, "Tables")
    if tabs:
        L += ["## Tables (enums and structures)", ""]
        for n, r, f in tabs:
            tb = r or f
            rm, fm = item_status(r, f)
            L.append(f"### {n} ({tb.get('Type')})")
            if rm != YES or fm != YES: L.append(f"Retail {rm} · Forever {fm}")
            fields = tb.get("Fields") or tb.get("Values") or []
            if fields: render_fields(L, fields)
            L.append("")
    return "\n".join(L) + "\n"

def write_essentials(lookup, labels):
    path = os.path.join(ROOT, "data", "essentials.json")
    if not os.path.exists(path): return
    groups = json.load(open(path, encoding="utf-8"))
    L = ["# Tracker essentials", "",
         "The APIs a loot, gold and farming tracker actually needs, grouped by feature. A good starting point for any tracker addon.", "",
         "📜 = not in Blizzard's generated docs (an older global). Its signature is in [LEGACY_GLOBALS.md](LEGACY_GLOBALS.md).", ""]
    for group, items in groups.items():
        if group.startswith("_"): continue
        L += [f"## {group}", "", "| API | Kind | System | Retail | Forever |", "|---|---|---|---|---|"]
        for n in items:
            if n in lookup:
                kind, sname, p, rm, fm = lookup[n]
                L.append(f"| `{n}` | {kind} | [{sname}]({p}) | {rm} | {fm} |")
            else:
                kind = "event" if n.isupper() else "function"
                ok = n in FS.get("function_level_verified", {})
                L.append(f"| `{n}` | {kind} | 📜 [legacy global](LEGACY_GLOBALS.md#{n.lower()}) | ❔ | {'✅' if ok else '❔'} |")
        L.append("")
    open(os.path.join(ROOT, "ESSENTIALS.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")

def load_any(src):
    if os.path.isfile(src):
        docs, m = load_savedvars(src)
        return docs, f"{m.get('version')}, build {m.get('build')}, interface {m.get('interface')}"
    return load_docs(src), None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--retail", required=True, help="Blizzard_APIDocumentationGenerated folder or an APIDump.lua")
    ap.add_argument("--forever", required=True, help="APIDump.lua SavedVariables from WoW Forever")
    ap.add_argument("--retail-label", default=None)
    a = ap.parse_args()
    rdocs, rlabel = load_any(a.retail)
    fdocs, flabel = load_any(a.forever)
    labels = {"retail": a.retail_label or rlabel or "Retail", "forever": flabel or "Forever"}
    p = os.path.join(ROOT, "data", "forever-status.json")
    if os.path.exists(p): FS.update(json.load(open(p, encoding="utf-8")))
    for d in ("systems", "widgets"):
        shutil.rmtree(os.path.join(ROOT, d), ignore_errors=True)
        os.makedirs(os.path.join(ROOT, d))
    key = lambda t: (t["Name"], t.get("Namespace") or "")
    keep = lambda docs: {key(t): t for t in docs if t.get("Type") in ("System", "ScriptObject")}
    R, F = keep(rdocs), keep(fdocs)
    keys = sorted(set(R) | set(F), key=lambda k: (k[0].lower(), k[1]))
    names = [k[0] for k in keys]
    idx_rows, wid_rows, fn_rows, ev_rows, lookup = [], [], [], [], {}
    counts = {}
    for k in keys:
        rt, ft = R.get(k), F.get(k)
        t = rt or ft
        kind = "widgets" if t["Type"] == "ScriptObject" else "systems"
        fname = slug(k[0]) if names.count(k[0]) == 1 else f"{slug(k[0])}-{slug(k[1] or 'global')}"
        path = f"{kind}/{fname}.md"
        with open(os.path.join(ROOT, path), "w", encoding="utf-8") as fh:
            fh.write(render_system(rt, ft, labels))
        st = system_status(rt, ft)
        counts[st] = counts.get(st, 0) + (kind == "systems")
        ns = t.get("Namespace")
        nf = len(merge(rt, ft, "Functions")); ne = len(merge(rt, ft, "Events"))
        row = f"| [{k[0]}]({path}) | {('`' + ns + '`') if ns else '_global_'} | {nf} | {ne} | {YES if rt else NO} | {st} |"
        (idx_rows if kind == "systems" else wid_rows).append(row)
        for n, r, f in merge(rt, ft, "Functions"):
            rm, fm = item_status(r, f, sig)
            full = f"{ns + '.' if ns else ''}{n}"
            fn_rows.append((full, k[0], path, rm, fm)); lookup[full] = ("function", k[0], path, rm, fm)
        for n, r, f in merge(rt, ft, "Events"):
            rm, fm = item_status(r, f, lambda v: [x["Name"] for x in v.get("Payload") or []])
            lit = (r or f)["LiteralName"]
            ev_rows.append((lit, k[0], path, rm, fm)); lookup[lit] = ("event", k[0], path, rm, fm)
    head_note = [f"Retail: {labels['retail']}. Forever: {labels['forever']}. Both come from the game's own API documentation (the data behind `/api`).", "",
                 "Marks: ✅ available, ❌ not available, ⚠️ exists in both but differs (signature, payload or members).", ""]
    summary = ", ".join(f"{v} {k}" for k, v in sorted(counts.items()))
    L = ["# System index", ""] + head_note + [f"Forever vs Retail: {summary}.", "", "Widget (frame/region) APIs are listed at the bottom.", "",
         "| System | Namespace | Functions | Events | Retail | Forever |", "|---|---|---|---|---|---|"] + idx_rows
    L += ["", "## Widget APIs", "", "| Widget API | Namespace | Functions | Events | Retail | Forever |", "|---|---|---|---|---|---|"] + wid_rows
    open(os.path.join(ROOT, "INDEX.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    L = ["# All functions (A–Z)", ""] + head_note + [f"{len(fn_rows)} functions. Ctrl+F friendly.", "", "| Function | System | Retail | Forever |", "|---|---|---|---|"]
    L += [f"| `{n}` | [{s_}]({p_}) | {rm} | {fm} |" for n, s_, p_, rm, fm in sorted(fn_rows, key=lambda x: x[0].lower())]
    open(os.path.join(ROOT, "FUNCTIONS.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    L = ["# All events (A–Z)", ""] + head_note + [f"{len(ev_rows)} events.", "", "| Event | System | Retail | Forever |", "|---|---|---|---|"]
    L += [f"| `{n}` | [{s_}]({p_}) | {rm} | {fm} |" for n, s_, p_, rm, fm in sorted(ev_rows)]
    open(os.path.join(ROOT, "EVENTS.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    write_diff(R, F, labels)
    write_essentials(lookup, labels)
    for name, docs, lab in (("retail", rdocs, labels["retail"]), ("forever", fdocs, labels["forever"])):
        with open(os.path.join(ROOT, "data", f"{name}.json"), "w", encoding="utf-8") as fh:
            json.dump({"source": lab, "tables": docs}, fh, indent=1, sort_keys=True)
    print(f"{len(keys)} systems+widgets, {len(fn_rows)} functions, {len(ev_rows)} events. Forever: {counts}")

def write_diff(R, F, labels):
    L = ["# Forever vs Retail differences", "", f"Retail: {labels['retail']}. Forever: {labels['forever']}.", "",
         "Everything not listed here is identical in both clients.", ""]
    only_r = [k for k in R if k not in F]; only_f = [k for k in F if k not in R]
    fmt = lambda k: f"{k[0]}" + (f" (`{k[1]}`)" if k[1] else "")
    L += ["## Systems only in Retail", ""] + [f"- {fmt(k)}" for k in sorted(only_r)] + [""]
    L += ["## Systems only in Forever", ""] + [f"- {fmt(k)}" for k in sorted(only_f)] + [""]
    L += ["## Systems in both that differ", ""]
    for k in sorted(set(R) & set(F), key=lambda k: k[0].lower()):
        rt, ft = R[k], F[k]
        if system_status(rt, ft).startswith(YES): continue
        L.append(f"### {fmt(k)}")
        ns = rt.get("Namespace"); prefix = ns + "." if ns else ""
        for src, label in (("Functions", "function"), ("Events", "event"), ("Tables", "table")):
            for n, r, f in merge(rt, ft, src):
                show = (r or f).get("LiteralName", n) if src == "Events" else (prefix + n if src == "Functions" else n)
                if not f: L.append(f"- ❌ {label} `{show}` not in Forever")
                elif not r: L.append(f"- ✅ {label} `{show}` only in Forever")
                elif src == "Functions" and sig(r) != sig(f):
                    L.append(f"- ⚠️ `{show}` signature differs. Retail: `{sig_text(prefix, r)}` · Forever: `{sig_text(prefix, f)}`")
                elif src == "Events" and [p["Name"] for p in r.get("Payload") or []] != [p["Name"] for p in f.get("Payload") or []]:
                    L.append(f"- ⚠️ event `{show}` payload differs")
        L.append("")
    open(os.path.join(ROOT, "DIFF.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")

if __name__ == "__main__":
    main()
