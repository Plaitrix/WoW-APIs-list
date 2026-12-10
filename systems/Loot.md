# Loot (`C_Loot`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Loot.GetLootRollDuration(rollID)` | duration | ✅ | ✅ |  |
| `C_Loot.IsLegacyLootModeEnabled()` | isLegacyLootModeEnabled | ✅ | ✅ |  |

### Signatures

#### C_Loot.GetLootRollDuration
```lua
C_Loot.GetLootRollDuration(rollID: number) -> duration: number?
```
Flags: secret args only when untainted

#### C_Loot.IsLegacyLootModeEnabled
```lua
C_Loot.IsLegacyLootModeEnabled() -> isLegacyLootModeEnabled: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `AZERITE_EMPOWERED_ITEM_LOOTED` | itemLink | ✅ | ✅ |  |
| `BONUS_ROLL_ACTIVATE` |  | ✅ | ✅ |  |
| `BONUS_ROLL_DEACTIVATE` |  | ✅ | ✅ |  |
| `BONUS_ROLL_FAILED` |  | ✅ | ✅ |  |
| `BONUS_ROLL_RESULT` | typeIdentifier, itemLink, quantity, specID, sex, personalLootToast, currencyID, isSecondaryResult, corrupted | ✅ | ✅ |  |
| `BONUS_ROLL_STARTED` |  | ✅ | ✅ |  |
| `CANCEL_ALL_LOOT_ROLLS` |  | ✅ | ✅ |  |
| `CANCEL_LOOT_ROLL` | rollID | ✅ | ✅ |  |
| `CONFIRM_DISENCHANT_ROLL` | rollID, rollType | ✅ | ✅ |  |
| `CONFIRM_LOOT_ROLL` | rollID, rollType, confirmReason | ✅ | ✅ |  |
| `ENCOUNTER_LOOT_RECEIVED` | encounterID, itemID, itemLink, quantity, itemName, fileName | ✅ | ✅ |  |
| `GARRISON_MISSION_BONUS_ROLL_LOOT` | itemID, quantity | ✅ | ✅ |  |
| `ITEM_PUSH` | bagSlot, iconFileID | ✅ | ✅ |  |
| `LEGACY_LOOT_RULES_CHANGED` | isLegacyLootModeEnabled | ✅ | ✅ |  |
| `LOOT_BIND_CONFIRM` | lootSlot | ✅ | ✅ |  |
| `LOOT_CLOSED` |  | ✅ | ✅ |  |
| `LOOT_ITEM_AVAILABLE` | itemTooltip, lootHandle | ✅ | ✅ |  |
| `LOOT_ITEM_ROLL_WON` | itemLink, rollQuantity, rollType, roll, upgraded | ✅ | ✅ |  |
| `LOOT_OPENED` | autoLoot, isFromItem | ✅ | ✅ |  |
| `LOOT_READY` | autoloot | ✅ | ✅ |  |
| `LOOT_ROLLS_COMPLETE` | lootHandle | ✅ | ✅ |  |
| `LOOT_SLOT_CHANGED` | lootSlot | ✅ | ✅ |  |
| `LOOT_SLOT_CLEARED` | lootSlot | ✅ | ✅ |  |
| `MAIN_SPEC_NEED_ROLL` | rollID, roll, isWinning | ✅ | ✅ |  |
| `OPEN_MASTER_LOOT_LIST` |  | ✅ | ✅ |  |
| `PET_BATTLE_LOOT_RECEIVED` | typeIdentifier, itemLink, quantity | ✅ | ✅ |  |
| `PLAYER_LOOT_SPEC_UPDATED` |  | ✅ | ✅ |  |
| `QUEST_CURRENCY_LOOT_RECEIVED` | questID, currencyId, quantity | ✅ | ✅ |  |
| `QUEST_LOOT_RECEIVED` | questID, itemLink, quantity | ✅ | ✅ |  |
| `SHOW_LOOT_TOAST` | typeIdentifier, itemLink, quantity, specID, sex, personalLootToast, toastMethod, lessAwesome, upgraded, corrupted | ✅ | ✅ |  |
| `SHOW_LOOT_TOAST_LEGENDARY_LOOTED` | itemLink | ✅ | ✅ |  |
| `SHOW_LOOT_TOAST_UPGRADE` | itemLink, quantity, specID, sex, baseQuality, personalLootToast, lessAwesome | ✅ | ✅ |  |
| `SHOW_PVP_FACTION_LOOT_TOAST` | typeIdentifier, itemLink, quantity, specID, sex, personalLootToast, lessAwesome | ✅ | ✅ |  |
| `SHOW_RATED_PVP_REWARD_TOAST` | typeIdentifier, itemLink, quantity, specID, sex, personalLootToast, lessAwesome | ✅ | ✅ |  |
| `START_LOOT_ROLL` | rollID, rollTime, lootHandle | ✅ | ✅ |  |
| `TRIAL_CAP_REACHED_MONEY` |  | ✅ | ✅ |  |
| `UPDATE_MASTER_LOOT_LIST` |  | ✅ | ✅ |  |

