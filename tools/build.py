#!/usr/bin/env python3
"""Build the Markdown reference from Blizzard_APIDocumentationGenerated.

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

def forever_status(name, fs):
    if name in fs["seen"]: return "yes"
    if name in fs.get("absent", []): return "no"
    lo, hi = fs["covered_range"]
    if lo <= name <= hi: return "not seen"
    return "unverified"

FS = {}
BADGE = {"yes": "✅ yes", "no": "❌ no", "not seen": "⚠️ not seen", "unverified": "❔ unverified"}

def esc(s):
    return str(s).replace("|", "\\|").replace("\n", " ")

def render_fields(lines, fields):
    lines.append("| Field | Type | Notes |")
    lines.append("|---|---|---|")
    for f in fields:
        note = []
        if f.get("Default") is not None: note.append(f"default {f['Default']}")
        if f.get("EnumValue") is not None: note.append(f"= {f['EnumValue']}")
        if f.get("Documentation"): note.append(" ".join(f["Documentation"]))
        lines.append(f"| `{f['Name']}` | {esc(type_str(f))} | {esc('; '.join(map(str, note)))} |")

def render_system(t, label, fs_status, kind, full=None):
    ns = t.get("Namespace")
    prefix = (ns + ".") if ns else ""
    L = [f"# {t['Name']}" + (f" (`{ns}`)" if ns else " (global functions)" if t.get("Functions") else ""), ""]
    L.append(f"- **Retail:** ✅ in {label}")
    L.append(f"- **Forever:** {BADGE[fs_status]}" + (" (system listed by `/api` in Forever)" if fs_status == "yes" and not full else ""))
    if full:
        L.append(f"- **Forever full check ({full['date']}):** {full['functions']} functions, {full['events']} events" + (f", {full['tables']} tables" if full.get('tables') else "") + f". {full['result']}")
    if t.get("Environment") and t["Environment"] != "All": L.append(f"- **Environment:** {t['Environment']}")
    L.append("")
    fns = t.get("Functions") or []
    evs = t.get("Events") or []
    tabs = t.get("Tables") or []
    if fns:
        L += ["## Functions", "", "| Function | Returns | Flags |", "|---|---|---|"]
        for f in sorted(fns, key=lambda x: x["Name"]):
            call = f"{prefix}{f['Name']}({args_str(f.get('Arguments'))})"
            rets = ", ".join(r["Name"] for r in (f.get("Returns") or []))
            L.append(f"| `{call}` | {esc(rets)} | {esc(', '.join(flags(f)))} |")
        L.append("")
        L += ["### Signatures", ""]
        for f in sorted(fns, key=lambda x: x["Name"]):
            L.append(f"#### {prefix}{f['Name']}")
            if f.get("Documentation"): L.append("> " + " ".join(f["Documentation"]))
            L.append("```lua")
            a = ", ".join(f"{x['Name']}: {type_str(x)}" for x in (f.get("Arguments") or []))
            r = ", ".join(f"{x['Name']}: {type_str(x)}" for x in (f.get("Returns") or []))
            L.append(f"{prefix}{f['Name']}({a})" + (f" -> {r}" if r else ""))
            L.append("```")
            fl = flags(f)
            if f.get("SecretArguments") == "AllowedWhenUntainted": fl.append("secret args only when untainted")
            if fl: L.append("Flags: " + ", ".join(fl))
            L.append("")
    if evs:
        L += ["## Events", "", "| Event | Payload | Notes |", "|---|---|---|"]
        for e in sorted(evs, key=lambda x: x["LiteralName"]):
            pl = ", ".join(p["Name"] + (" (never secret)" if p.get("NeverSecret") else "") for p in (e.get("Payload") or []))
            note = []
            if e.get("SecretInChatMessagingLockdown"): note.append("secret in chat lockdown")
            if e.get("HasRestrictions"): note.append("restricted")
            if e.get("UniqueEvent"): note.append("unique")
            if e.get("CallbackEvent"): note.append("callback")
            L.append(f"| `{e['LiteralName']}` | {esc(pl)} | {esc(', '.join(note))} |")
        L.append("")
    if tabs:
        L += ["## Tables (enums and structures)", ""]
        for tb in sorted(tabs, key=lambda x: x["Name"]):
            L.append(f"### {tb['Name']} ({tb.get('Type')})")
            fields = tb.get("Fields") or tb.get("Values") or []
            if fields: render_fields(L, fields)
            L.append("")
    return "\n".join(L) + "\n"

def write_essentials(all_fns, all_evs, label):
    path = os.path.join(ROOT, "data", "essentials.json")
    if not os.path.exists(path): return
    groups = json.load(open(path, encoding="utf-8"))
    lookup = {n: (s, p, st, "function") for n, s, p, st in all_fns}
    lookup.update({n: (s, p, st, "event") for n, s, p, st in all_evs})
    L = ["# Tracker essentials", "",
         "The APIs a loot, gold and farming tracker actually needs, grouped by feature. A good starting point for any tracker addon.",
         f"Links go to the full system page ({label}).", "",
         "📜 = not in Blizzard's generated docs (an older global). Its signature is in [LEGACY_GLOBALS.md](LEGACY_GLOBALS.md).", ""]
    for group, items in groups.items():
        if group.startswith("_"): continue
        L += [f"## {group}", "", "| API | Kind | System | Forever |", "|---|---|---|---|"]
        for n in items:
            if n in lookup:
                s, p, st, kind = lookup[n]
                L.append(f"| `{n}` | {kind} | [{s}]({p}) | {BADGE[st]} |")
            else:
                kind = "event" if n.isupper() else "function"
                ok = n in FS.get("function_level_verified", {})
                L.append(f"| `{n}` | {kind} | 📜 [legacy global](LEGACY_GLOBALS.md#{n.lower()}) | {'✅ yes' if ok else '❔ unverified'} |")
        L.append("")
    open(os.path.join(ROOT, "ESSENTIALS.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--label", default="Retail")
    a = ap.parse_args()
    docs = load_docs(a.src)
    if os.path.isfile(a.src) and a.label == "Retail":
        m = load_savedvars(a.src)[1]
        a.label = f"client {m.get('version')} (build {m.get('build')}, interface {m.get('interface')})"
    with open(os.path.join(ROOT, "data", "forever-status.json"), encoding="utf-8") as f:
        fs = json.load(f)
    FS.update(fs)
    for d in ("systems", "widgets"):
        shutil.rmtree(os.path.join(ROOT, d), ignore_errors=True)
        os.makedirs(os.path.join(ROOT, d))
    systems = [t for t in docs if t.get("Type") == "System"]
    widgets = [t for t in docs if t.get("Type") == "ScriptObject"]
    idx_rows, all_fns, all_evs = [], [], []
    names = [t["Name"] for t in systems + widgets]
    for t in sorted(systems + widgets, key=lambda x: (x["Name"].lower(), x.get("Namespace") or "")):
        kind = "widgets" if t["Type"] == "ScriptObject" else "systems"
        st = forever_status(t["Name"], fs)
        fname = slug(t["Name"]) if names.count(t["Name"]) == 1 else f"{slug(t['Name'])}-{slug(t.get('Namespace') or 'global')}"
        path = f"{kind}/{fname}.md"
        with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f:
            f.write(render_system(t, a.label, st, kind, fs.get("systems_checked_in_full", {}).get(t["Name"])))
        nf, ne = len(t.get("Functions") or []), len(t.get("Events") or [])
        if kind == "systems":
            full = fs.get("systems_checked_in_full", {}).get(t["Name"])
            mark = BADGE[st] + ((" (full list checked)" if full["result"].startswith("Identical") else " (full list checked, differs)") if full else "")
            idx_rows.append(f"| [{t['Name']}]({path}) | {('`'+t['Namespace']+'`') if t.get('Namespace') else '_global_'} | {nf} | {ne} | {mark} |")
        ns = t.get("Namespace")
        for fn in t.get("Functions") or []:
            all_fns.append((f"{ns+'.' if ns else ''}{fn['Name']}", t["Name"], path, st))
        for ev in t.get("Events") or []:
            all_evs.append((ev["LiteralName"], t["Name"], path, st))
    known = {t["Name"] for t in docs}
    forever_only = sorted(n for n in fs["seen"] if n not in known)
    stats = {k: sum(1 for r in idx_rows if BADGE[k] in r) for k in BADGE}
    L = ["# System index", "",
         f"Source: Blizzard's generated API docs, {a.label}. Forever status comes from `/api` lists checked in game ({fs['client']}).", "",
         "Legend: ✅ yes = listed by `/api` in Forever. ❌ no = confirmed missing. ⚠️ not seen = inside the range checked in game but not listed, so probably missing. ❔ unverified = not checked yet.", "",
         f"Forever: {stats['yes']} confirmed, {stats['not seen']} not seen, {stats['no']} missing, {stats['unverified']} unverified.", "",
         "Widget (frame/region) APIs are in [widgets/](widgets/).", "",
         "| System | Namespace | Functions | Events | Forever |", "|---|---|---|---|---|"] + idx_rows
    if forever_only:
        L += ["", "## Listed in Forever but not in the Retail docs", ""] + [f"- {n}" for n in forever_only]
    open(os.path.join(ROOT, "INDEX.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    L = ["# All functions (A–Z)", "", f"{len(all_fns)} functions, {a.label}. Ctrl+F friendly.", "", "| Function | System | Forever |", "|---|---|---|"]
    L += [f"| `{n}` | [{s}]({p}) | {BADGE[st]} |" for n, s, p, st in sorted(all_fns, key=lambda x: x[0].lower())]
    open(os.path.join(ROOT, "FUNCTIONS.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    L = ["# All events (A–Z)", "", f"{len(all_evs)} events, {a.label}.", "", "| Event | System | Forever |", "|---|---|---|"]
    L += [f"| `{n}` | [{s}]({p}) | {BADGE[st]} |" for n, s, p, st in sorted(all_evs)]
    open(os.path.join(ROOT, "EVENTS.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    write_essentials(all_fns, all_evs, a.label)
    with open(os.path.join(ROOT, "data", "api.json"), "w", encoding="utf-8") as f:
        json.dump({"source": a.label, "tables": docs}, f, indent=1, sort_keys=True)
    print(f"{len(systems)} systems, {len(widgets)} widget APIs, {len(all_fns)} functions, {len(all_evs)} events; forever-only: {forever_only}")

if __name__ == "__main__":
    main()
