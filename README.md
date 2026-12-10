# WoW APIs list

A quick-lookup reference for World of Warcraft addon APIs, sorted by system, with **WoW Forever** and **Retail** availability side by side.

> Community project. Not affiliated with or endorsed by Blizzard Entertainment. The function and event data is generated from the API documentation that ships with the game client.

## Start here

| I want to… | Go to |
|---|---|
| Browse every system (`C_Loot`, `C_Map`, …) | [INDEX.md](INDEX.md) |
| See exactly what's different between Forever and Retail | [DIFF.md](DIFF.md) |
| Find a function by name (Ctrl+F) | [FUNCTIONS.md](FUNCTIONS.md) |
| Find an event by name | [EVENTS.md](EVENTS.md) |
| See what a tracker addon needs, by feature | [ESSENTIALS.md](ESSENTIALS.md) |
| Use an old global that isn't in Blizzard's docs (`GetLootSlotInfo`, mail, trade) | [LEGACY_GLOBALS.md](LEGACY_GLOBALS.md) |
| Understand Midnight's secret values and combat restrictions | [notes/secret-values.md](notes/secret-values.md) |
| Get prices from TSM or Auctionator | [thirdparty/TSM_API.md](thirdparty/TSM_API.md), [thirdparty/Auctionator.md](thirdparty/Auctionator.md) |
| Frame / texture / font string methods | [widgets/](widgets/) |
| Raw data for tools | [data/retail.json](data/retail.json), [data/forever.json](data/forever.json) |

## What's in a system page
Every page in [systems/](systems/) has:
- **Functions**: a summary table, then full signatures with argument and return types (`?` = can be nil, `[arg]` = optional).
- **Flags** from Blizzard's docs: secret returns, protected, restrictions (see [notes/secret-values.md](notes/secret-values.md)).
- **Events** with their payloads.
- **Tables**: the enums and structures the system uses.

## Versions and status

| Client | Version | Interface | Source |
|---|---|---|---|
| Retail | 12.1.7 (build 71401) | 120107 | Blizzard's generated API docs, via [Gethe/wow-ui-source](https://github.com/Gethe/wow-ui-source) |
| WoW Forever | 1.60.1 (build 71346) | 16001 | Dumped in game with [tools/APIDump](tools/APIDump) |

Both clients are fully covered, so every system, function and event has a **Retail** and a **Forever** mark:

| Mark | Meaning |
|---|---|
| ✅ | Available |
| ❌ | Not available in that client |
| ⚠️ | In both, but the signature, payload or members differ |

Forever is built on the Retail client and is almost the same: 307 systems are identical, 21 differ slightly, 6 are Retail only and 1 (`C_SwingTimer`) is Forever only. All differences are listed in [DIFF.md](DIFF.md).

## Updating
The pages are generated. Don't edit `INDEX.md`, `DIFF.md`, `FUNCTIONS.md`, `EVENTS.md`, `ESSENTIALS.md`, `systems/` or `widgets/` by hand. See [tools/README.md](tools/README.md).

## License
MIT for this repository's own tools and writing. API names and signatures describe Blizzard's game client; World of Warcraft is a trademark of Blizzard Entertainment.
