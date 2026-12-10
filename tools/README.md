# Rebuilding the reference

`tools/build.py` compares two clients' API documentation and writes every generated page. It reads Blizzard's Lua doc tables and APIDump files **as data** (it parses them, it never runs them). Python 3 only, no packages.

```bash
python tools/build.py \
  --retail  <path-to>/wow-ui-source/Interface/AddOns/Blizzard_APIDocumentationGenerated \
  --retail-label "12.1.7, build 71401, interface 120107" \
  --forever data/dumps/forever-1.60.1-71346.lua
```
`--retail` and `--forever` each take either a `Blizzard_APIDocumentationGenerated` folder or an APIDump file.

## Getting the data

**Retail:** the community mirror of the game's UI code, [Gethe/wow-ui-source](https://github.com/Gethe/wow-ui-source), branch `live`:
```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/Gethe/wow-ui-source
cd wow-ui-source && git sparse-checkout set Interface/AddOns/Blizzard_APIDocumentationGenerated
```

**Forever (or any client): the APIDump addon.** `tools/APIDump` is a tiny addon that saves the game's own `/api` documentation to a file.
1. Copy the `APIDump` folder into the game's `Interface/AddOns` folder.
2. In game type `/apidump`, then `/reload`.
3. The file is `WTF/Account/<ACCOUNT>/SavedVariables/APIDump.lua`. Save it as `data/dumps/forever-<version>-<build>.lua` and rebuild.

## Inputs
| File | Purpose |
|---|---|
| `data/dumps/*.lua` | APIDump files from the game |
| `data/forever-status.json` | Old globals confirmed by hand in Forever |
| `data/essentials.json` | Feature groups for ESSENTIALS.md |
