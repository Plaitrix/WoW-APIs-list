# Contributing

Thanks for helping! The most valuable thing right now is **checking which systems exist in WoW Forever**.

## 1. Refresh the data after a game patch
When Retail or Forever patches, the pages need new data:
- **Forever (or any client):** install the [APIDump](tools/APIDump) addon, type `/apidump`, then `/reload`, and attach `WTF/Account/<ACCOUNT>/SavedVariables/APIDump.lua` to an issue (or add it to `data/dumps/` in a PR).
- **Retail:** update the `wow-ui-source` checkout. See [tools/README.md](tools/README.md).

To check a single function or global in game, use `/run print(...)`, not `/dump` (in Forever `/dump` can print nothing). Example: `/run print(C_Loot.GetLootRollDuration ~= nil, GetLootSlotInfo ~= nil)` prints `true true` if both exist.

## 2. Fix hand-written pages
These are written by people and PRs are welcome:
- [LEGACY_GLOBALS.md](LEGACY_GLOBALS.md): mark a global ✅ when you've confirmed it in game, or fix a signature.
- [thirdparty/](thirdparty/): TSM and Auctionator APIs. Check against the addon's own source.
- [notes/](notes/): guides and gotchas.
- `data/essentials.json`: the feature list behind [ESSENTIALS.md](ESSENTIALS.md).
- `data/forever-status.json`: old globals (from LEGACY_GLOBALS.md) confirmed in Forever. These aren't in the dump, so they're checked by hand.

## 3. Don't hand-edit generated files
`INDEX.md`, `DIFF.md`, `FUNCTIONS.md`, `EVENTS.md`, `ESSENTIALS.md`, `systems/`, `widgets/`, `data/retail.json` and `data/forever.json` are rebuilt by `tools/build.py`. Change the inputs (`data/*.json` or the script), then rebuild as described in [tools/README.md](tools/README.md), and commit both.

## Pull requests
- One topic per PR.
- Say how you checked it (in-game command, client version, source file).
- Don't paste large chunks of Blizzard UI code. Names, signatures and short examples are fine.
