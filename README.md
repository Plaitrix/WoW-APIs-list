# WoW APIs list

A quick-lookup reference for World of Warcraft addon APIs, sorted by system, with **WoW Forever** and **Retail** availability side by side.

> Community project. Not affiliated with or endorsed by Blizzard Entertainment. The function and event data is generated from the API documentation that ships with the game client.

## Start here

| I want to… | Go to |
|---|---|
| Browse every system (`C_Loot`, `C_Map`, …) | [INDEX.md](INDEX.md) |
| Find a function by name (Ctrl+F) | [FUNCTIONS.md](FUNCTIONS.md) |
| Find an event by name | [EVENTS.md](EVENTS.md) |
| See what a tracker addon needs, by feature | [ESSENTIALS.md](ESSENTIALS.md) |
| Use an old global that isn't in Blizzard's docs (`GetLootSlotInfo`, mail, trade) | [LEGACY_GLOBALS.md](LEGACY_GLOBALS.md) |
| Understand Midnight's secret values and combat restrictions | [notes/secret-values.md](notes/secret-values.md) |
| Get prices from TSM or Auctionator | [thirdparty/TSM_API.md](thirdparty/TSM_API.md), [thirdparty/Auctionator.md](thirdparty/Auctionator.md) |
| Frame / texture / font string methods | [widgets/](widgets/) |
| Raw data for tools | [data/api.json](data/api.json) |

## What's in a system page
Every page in [systems/](systems/) has:
- **Functions**: a summary table, then full signatures with argument and return types (`?` = can be nil, `[arg]` = optional).
- **Flags** from Blizzard's docs: secret returns, protected, restrictions (see [notes/secret-values.md](notes/secret-values.md)).
- **Events** with their payloads.
- **Tables**: the enums and structures the system uses.

## Versions and status

| Client | Version | Interface |
|---|---|---|
| Retail | 12.1.7 (build 71401) | 120107 |
| WoW Forever | 1.60.1 | 16001 |

All data comes from **Retail 12.1.7**. Forever runs on the same modern client, so most of it applies, but Forever doesn't have every system. Each system is marked:

| Mark | Meaning |
|---|---|
| ✅ yes | Listed by `/api` in Forever |
| ❌ no | Checked in Forever and missing |
| ⚠️ not seen | In a range checked in game but not listed, so probably missing |
| ❔ unverified | Not checked in Forever yet |

So far systems **SecretUtil → ZoneScript** have been checked in Forever. **A → S are still unverified.** Help is very welcome: see [CONTRIBUTING.md](CONTRIBUTING.md).

## Updating
The pages are generated. Don't edit `INDEX.md`, `FUNCTIONS.md`, `EVENTS.md`, `ESSENTIALS.md`, `systems/` or `widgets/` by hand. See [tools/README.md](tools/README.md).

## License
MIT for this repository's own tools and writing. API names and signatures describe Blizzard's game client; World of Warcraft is a trademark of Blizzard Entertainment.
