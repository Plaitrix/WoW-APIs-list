#!/usr/bin/env python3
"""Record a Forever `/api <System> list` dump in data/forever-status.json.

Usage: python tools/mark_checked.py dump.txt [--date YYYY-MM-DD]
Paste one or more "All API in <System>" blocks into dump.txt. Each system is
compared with data/api.json (Retail); the result is saved, then run
tools/build.py to regenerate the pages.
"""
import argparse, datetime, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def parse(text):
    out, cur = {}, None
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"All API in (\S+)", line)
        if m:
            cur = out.setdefault(m.group(1), {"functions": set(), "events": set(), "tables": set()}); continue
        if not cur: continue
        if m := re.match(r"function (?:[\w]+\.)?(\w+)\(", line): cur["functions"].add(m.group(1))
        elif m := re.match(r"event Event\.\w+\.(\w+)", line): cur["events"].add(m.group(1))
        elif m := re.match(r"(?:enumeration|structure|constants|callbacktype)\s+(?:Enum\.)?(\w+)", line, re.I): cur["tables"].add(m.group(1))
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("dump"); ap.add_argument("--date", default=datetime.date.today().isoformat())
    a = ap.parse_args()
    api = {t["Name"]: t for t in json.load(open(os.path.join(ROOT, "data", "api.json")))["tables"] if t.get("Type") == "System"}
    p = os.path.join(ROOT, "data", "forever-status.json"); fs = json.load(open(p))
    for name, got in parse(open(a.dump, encoding="utf-8").read()).items():
        rt = api.get(name)
        entry = {"date": a.date, "functions": len(got["functions"]), "events": len(got["events"]), "tables": len(got["tables"])}
        if rt is None:
            entry["result"] = "Not in the Retail docs (Forever only)."
        else:
            diffs = []
            for key, src in (("functions", "Functions"), ("events", "Events"), ("tables", "Tables")):
                retail = {x["Name"] for x in rt.get(src) or []}
                if missing := sorted(retail - got[key]): diffs.append(f"{key} missing in Forever: {', '.join(missing)}")
                if extra := sorted(got[key] - retail): diffs.append(f"{key} only in Forever: {', '.join(extra)}")
            entry["result"] = "Identical to Retail." if not diffs else "Differs from Retail. " + "; ".join(diffs) + "."
        if name not in fs["seen"]: fs["seen"].append(name)
        fs.setdefault("systems_checked_in_full", {})[name] = entry
        print(f"{name}: {entry['result']}")
    fs["seen"].sort()
    json.dump(fs, open(p, "w"), indent=1)

if __name__ == "__main__":
    main()
