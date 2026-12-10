# Midnight addon restrictions and secret values

Retail 12.x (Midnight) and WoW Forever (built on the same client) restrict what addons can read during combat and in competitive content. If your addon "suddenly gets nothing" in a dungeon, raid boss or arena, this is usually why.

## What changed
- **No combat log for addons.** `COMBAT_LOG_EVENT_UNFILTERED` is marked restricted, and the old `CombatLogGetCurrentEventInfo` global is gone from the docs. Read loot from the loot window (`LOOT_READY`, `GetLootSlotInfo`) instead of chat or the combat log.
- **Secret values.** Some API returns and event payloads come back as *secret* values: you can pass them to Blizzard widgets for display, but you can't compare them, do math with them, or store them. This applies to unit identity, health, power, auras, cooldowns, spellcasts and chat messages while restrictions are active (encounters, Mythic+, PvP).
- **Chat lockdown.** Chat events such as `CHAT_MSG_LOOT` and `CHAT_MSG_MONEY` can deliver secret payloads (message text, sender) during restricted content. In the event tables, payload fields marked *(never secret)* are always readable; the rest may not be. Functions flagged "secret in chat lockdown" follow the same rule.

## How to code around it
```lua
local function safe(v) if issecretvalue(v) then return nil end return v end

local name = safe(UnitName("target"))   -- nil while it's secret
if name then ... end
```
- Check with `issecretvalue(v)` or `canaccessvalue(v)` before using a value. `hasanysecretvalues(...)` checks several at once.
- `C_RestrictedActions.IsAddOnRestrictionActive(type)` / `GetAddOnRestrictionState` and the `ADDON_RESTRICTION_STATE_CHANGED` event tell you when restrictions turn on and off.
- `C_Secrets.Should*BeSecret(...)` tells you ahead of time whether a given value will be secret.

## Reading the flags in this repo
Each function in `systems/*.md` lists flags from Blizzard's docs:

| Flag | Meaning |
|---|---|
| secret returns | Returns can be secret values |
| secret in chat lockdown | Secret while chat messaging is locked down |
| secret when unit identity / stats / aura / spellcast / cooldowns restricted | Secret under that specific restriction |
| no secret args | Throws if you pass it a secret value |
| secret args ok | Accepts secret values even from addon code |
| secret args only when untainted | Only Blizzard (untainted) code may pass secrets; addons can't |
| protected | Can't be called by addons in combat (or at all) |
| never secret | Guaranteed plain values |

See [systems/FrameScript.md](../systems/FrameScript.md) for `issecretvalue`, `canaccessvalue`, `scrubsecretvalues` and friends, and [systems/SecretUtil.md](../systems/SecretUtil.md) for `C_Secrets`.
