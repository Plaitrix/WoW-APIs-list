# LootHistory (`C_LootHistory`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_LootHistory.GetAllEncounterInfos()` | infos | ✅ | ✅ |  |
| `C_LootHistory.GetInfoForEncounter(encounterID)` | info | ✅ | ✅ |  |
| `C_LootHistory.GetLootHistoryTime()` | time | ✅ | ✅ |  |
| `C_LootHistory.GetSortedDropsForEncounter(encounterID)` | drops | ✅ | ✅ |  |
| `C_LootHistory.GetSortedInfoForDrop(encounterID, lootListKey)` | info | ✅ | ✅ |  |

### Signatures

#### C_LootHistory.GetAllEncounterInfos
```lua
C_LootHistory.GetAllEncounterInfos() -> infos: EncounterLootInfo[]
```

#### C_LootHistory.GetInfoForEncounter
```lua
C_LootHistory.GetInfoForEncounter(encounterID: number) -> info: EncounterLootInfo?
```
Flags: secret args only when untainted

#### C_LootHistory.GetLootHistoryTime
```lua
C_LootHistory.GetLootHistoryTime() -> time: number
```

#### C_LootHistory.GetSortedDropsForEncounter
```lua
C_LootHistory.GetSortedDropsForEncounter(encounterID: number) -> drops: EncounterLootDropInfo[]?
```
Flags: secret args only when untainted

#### C_LootHistory.GetSortedInfoForDrop
```lua
C_LootHistory.GetSortedInfoForDrop(encounterID: number, lootListKey: number) -> info: EncounterLootDropInfo?
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `LOOT_HISTORY_CLEAR_HISTORY` |  | ✅ | ✅ |  |
| `LOOT_HISTORY_GO_TO_ENCOUNTER` | encounterID | ✅ | ✅ | unique |
| `LOOT_HISTORY_ONE_HUNDRED_ROLL` | encounterID, lootListKey | ✅ | ✅ |  |
| `LOOT_HISTORY_UPDATE_DROP` | encounterID, lootListKey | ✅ | ✅ | unique |
| `LOOT_HISTORY_UPDATE_ENCOUNTER` | encounterID | ✅ | ✅ | unique |

## Tables (enums and structures)

### EncounterLootDropInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `lootListKey` | number |  |
| `itemHyperlink` | string |  |
| `playerRollState` | EncounterLootDropRollState |  |
| `currentLeader` | EncounterLootDropRollInfo? |  |
| `isTied` | bool | default False |
| `winner` | EncounterLootDropRollInfo? |  |
| `allPassed` | bool | default False |
| `rollInfos` | EncounterLootDropRollInfo[] |  |
| `startTime` | number |  |
| `duration` | number |  |

### EncounterLootDropRollInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `playerName` | string |  |
| `playerGUID` | WOWGUID |  |
| `playerClass` | string |  |
| `isSelf` | bool |  |
| `state` | EncounterLootDropRollState |  |
| `isWinner` | bool | default False |
| `roll` | number? |  |

### EncounterLootDropRollState (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `NeedMainSpec` | EncounterLootDropRollState | = 0 |
| `NeedOffSpec` | EncounterLootDropRollState | = 1 |
| `Transmog` | EncounterLootDropRollState | = 2 |
| `Greed` | EncounterLootDropRollState | = 3 |
| `NoRoll` | EncounterLootDropRollState | = 4 |
| `Pass` | EncounterLootDropRollState | = 5 |

### EncounterLootDrops (Structure)
| Field | Type | Notes |
|---|---|---|
| `encounterID` | number |  |
| `drops` | EncounterLootDropInfo[] |  |

### EncounterLootInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `encounterName` | string |  |
| `encounterID` | number |  |
| `startTime` | number |  |
| `duration` | number |  |

