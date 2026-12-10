# Rebuilding the reference

`tools/build.py` reads Blizzard's `Blizzard_APIDocumentationGenerated` Lua files **as data** (it parses the tables, it never runs them) and writes every generated page. Python 3 only, no packages.

```bash
python tools/build.py <path-to>/Blizzard_APIDocumentationGenerated --label "Retail 12.1.7 (build 71401)"
```

## Getting the docs folder

**Retail:** the community mirror of the game's UI code, [Gethe/wow-ui-source](https://github.com/Gethe/wow-ui-source), branch `live`:
```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/Gethe/wow-ui-source
cd wow-ui-source && git sparse-checkout set Interface/AddOns/Blizzard_APIDocumentationGenerated
```

**Any client, including Forever:** export the UI code from the game itself.
1. Add `-console` to the game's launch options (Battle.net: game settings → Additional command line arguments).
2. At the login screen press `` ` `` to open the console and run `exportInterfaceFiles code`.
3. The files appear in `BlizzardInterfaceCode/Interface/AddOns/Blizzard_APIDocumentationGenerated` inside the game folder.

A Forever export would let us generate Forever pages directly instead of marking Retail data. If you do one, please open an issue.

## Inputs
| File | Purpose |
|---|---|
| `data/forever-status.json` | Which systems were seen (or confirmed missing) in Forever via `/api` |
| `data/essentials.json` | Feature groups for ESSENTIALS.md |
| `tools/mark_checked.py` | Paste Forever `/api <System> list` output into a file, run this to compare it with Retail and record it, then rerun `build.py` |
