# Contributing

Thanks for helping! The most valuable thing right now is **checking which systems exist in WoW Forever**.

## 1. Verify Forever systems (no coding needed)

**Easiest:** install the [APIDump](tools/APIDump) addon, type `/apidump` then `/reload`, and attach `WTF/Account/<ACCOUNT>/SavedVariables/APIDump.lua` to an issue. That covers every system at once.

By hand:
1. Log in to WoW Forever and type `/api system list`.
2. Compare what you see with the ❔ rows in [INDEX.md](INDEX.md).
3. For a single system, `/api <SystemName> list` shows every function, event and table. Paste the output into a text file and run `python tools/mark_checked.py dump.txt`: it compares it with Retail and records the result. Or just paste the output into an issue.
4. Open an issue with the **Forever verification** template and paste the names (or screenshots), or edit `data/forever-status.json` directly:
   - add names you saw to `"seen"`,
   - add names you confirmed are missing to `"absent"`,
   - widen `"covered_range"` if you checked a full alphabetical range. Note `/api` sorts by plain ASCII, so uppercase comes first (`TTSSettings` before `TalkingHead`).
5. Mention the client version (`/run print(GetBuildInfo())`).

To check a single function or global, use `/run print(...)`, not `/dump` (in Forever `/dump` can print nothing). Example: `/run print(C_Loot.GetLootRollDuration ~= nil, GetLootSlotInfo ~= nil)` prints `true true` if both exist.

## 2. Fix hand-written pages
These are written by people and PRs are welcome:
- [LEGACY_GLOBALS.md](LEGACY_GLOBALS.md): mark a global ✅ when you've confirmed it in game, or fix a signature.
- [thirdparty/](thirdparty/): TSM and Auctionator APIs. Check against the addon's own source.
- [notes/](notes/): guides and gotchas.
- `data/essentials.json`: the feature list behind [ESSENTIALS.md](ESSENTIALS.md).

## 3. Don't hand-edit generated files
`INDEX.md`, `FUNCTIONS.md`, `EVENTS.md`, `ESSENTIALS.md`, `systems/`, `widgets/` and `data/api.json` are rebuilt by `tools/build.py`. Change the inputs (`data/*.json` or the script), then rebuild as described in [tools/README.md](tools/README.md), and commit both.

## Pull requests
- One topic per PR.
- Say how you checked it (in-game command, client version, source file).
- Don't paste large chunks of Blizzard UI code. Names, signatures and short examples are fine.
