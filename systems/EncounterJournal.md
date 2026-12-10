# EncounterJournal (`C_EncounterJournal`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_EncounterJournal.GetBaseDifficultyID(difficultyID)` | baseDifficultyID | ✅ | ✅ |  |
| `C_EncounterJournal.GetDungeonEntrancesForMap(uiMapID)` | dungeonEntrances | ✅ | ✅ |  |
| `C_EncounterJournal.GetEncounterJournalLink(linkType, ID, displayText, difficultyID)` | link | ✅ | ✅ |  |
| `C_EncounterJournal.GetEncountersOnMap(uiMapID)` | encounters | ✅ | ✅ |  |
| `C_EncounterJournal.GetInstanceForGameMap(mapID)` | journalInstanceID | ✅ | ✅ |  |
| `C_EncounterJournal.GetLootInfo(id)` | itemInfo | ✅ | ✅ |  |
| `C_EncounterJournal.GetLootInfoByIndex(index, [encounterIndex])` | itemInfo | ✅ | ✅ |  |
| `C_EncounterJournal.GetSectionIconFlags(sectionID)` | iconFlags | ✅ | ✅ |  |
| `C_EncounterJournal.GetSectionInfo(sectionID)` | info | ✅ | ✅ |  |
| `C_EncounterJournal.GetSlotFilter()` | filter | ✅ | ✅ |  |
| `C_EncounterJournal.InitalizeSelectedTier()` |  | ✅ | ✅ |  |
| `C_EncounterJournal.InstanceHasDifficultyID(difficultyID)` | hasDifficultyID | ✅ | ✅ |  |
| `C_EncounterJournal.InstanceHasLoot([instanceID])` | hasLoot | ✅ | ✅ |  |
| `C_EncounterJournal.IsEncounterComplete(journalEncounterID)` | isEncounterComplete | ✅ | ✅ |  |
| `C_EncounterJournal.OnClose()` |  | ✅ | ✅ | restricted |
| `C_EncounterJournal.OnOpen()` |  | ✅ | ✅ | restricted |
| `C_EncounterJournal.ResetSlotFilter()` |  | ✅ | ✅ |  |
| `C_EncounterJournal.SetPreviewMythicPlusLevel(level)` |  | ✅ | ✅ |  |
| `C_EncounterJournal.SetPreviewPvpTier(tier)` |  | ✅ | ✅ |  |
| `C_EncounterJournal.SetSlotFilter(filterSlot)` |  | ✅ | ✅ |  |
| `C_EncounterJournal.SetTab(tabIdx)` |  | ✅ | ✅ | restricted |
| `C_EncounterJournal.StartArathiRPE()` |  | ✅ | ✅ |  |

### Signatures

#### C_EncounterJournal.GetBaseDifficultyID
```lua
C_EncounterJournal.GetBaseDifficultyID(difficultyID: number) -> baseDifficultyID: number
```
Flags: secret args only when untainted

#### C_EncounterJournal.GetDungeonEntrancesForMap
```lua
C_EncounterJournal.GetDungeonEntrancesForMap(uiMapID: number) -> dungeonEntrances: DungeonEntranceMapInfo[]
```
Flags: secret args only when untainted

#### C_EncounterJournal.GetEncounterJournalLink
```lua
C_EncounterJournal.GetEncounterJournalLink(linkType: JournalLinkTypes, ID: number, displayText: string, difficultyID: number) -> link: string
```
Flags: secret args only when untainted

#### C_EncounterJournal.GetEncountersOnMap
```lua
C_EncounterJournal.GetEncountersOnMap(uiMapID: number) -> encounters: EncounterJournalMapEncounterInfo[]
```
Flags: secret args only when untainted

#### C_EncounterJournal.GetInstanceForGameMap
> GameMap as opposed to UIMap since we use a mapID not a uiMapID.
```lua
C_EncounterJournal.GetInstanceForGameMap(mapID: number) -> journalInstanceID: number?
```
Flags: secret args only when untainted

#### C_EncounterJournal.GetLootInfo
```lua
C_EncounterJournal.GetLootInfo(id: number) -> itemInfo: EncounterJournalItemInfo
```
Flags: secret args only when untainted

#### C_EncounterJournal.GetLootInfoByIndex
```lua
C_EncounterJournal.GetLootInfoByIndex(index: luaIndex, encounterIndex: luaIndex?) -> itemInfo: EncounterJournalItemInfo
```
Flags: secret args only when untainted

#### C_EncounterJournal.GetSectionIconFlags
> Represents the icon indices for this EJ section.  An icon index can be used to arrive at texture coordinates for specific encounter types, e.g.: EncounterJournal_SetFlagIcon
```lua
C_EncounterJournal.GetSectionIconFlags(sectionID: number) -> iconFlags: number[]?
```
Flags: secret args only when untainted

#### C_EncounterJournal.GetSectionInfo
```lua
C_EncounterJournal.GetSectionInfo(sectionID: number) -> info: EncounterJournalSectionInfo
```
Flags: secret args only when untainted

#### C_EncounterJournal.GetSlotFilter
```lua
C_EncounterJournal.GetSlotFilter() -> filter: ItemSlotFilterType
```

#### C_EncounterJournal.InitalizeSelectedTier
```lua
C_EncounterJournal.InitalizeSelectedTier()
```

#### C_EncounterJournal.InstanceHasDifficultyID
```lua
C_EncounterJournal.InstanceHasDifficultyID(difficultyID: number) -> hasDifficultyID: bool
```
Flags: secret args only when untainted

#### C_EncounterJournal.InstanceHasLoot
```lua
C_EncounterJournal.InstanceHasLoot(instanceID: number?) -> hasLoot: bool
```
Flags: secret args only when untainted

#### C_EncounterJournal.IsEncounterComplete
```lua
C_EncounterJournal.IsEncounterComplete(journalEncounterID: number) -> isEncounterComplete: bool
```
Flags: secret args only when untainted

#### C_EncounterJournal.OnClose
```lua
C_EncounterJournal.OnClose()
```
Flags: restricted

#### C_EncounterJournal.OnOpen
```lua
C_EncounterJournal.OnOpen()
```
Flags: restricted

#### C_EncounterJournal.ResetSlotFilter
```lua
C_EncounterJournal.ResetSlotFilter()
```

#### C_EncounterJournal.SetPreviewMythicPlusLevel
```lua
C_EncounterJournal.SetPreviewMythicPlusLevel(level: number)
```
Flags: secret args only when untainted

#### C_EncounterJournal.SetPreviewPvpTier
```lua
C_EncounterJournal.SetPreviewPvpTier(tier: number)
```
Flags: secret args only when untainted

#### C_EncounterJournal.SetSlotFilter
```lua
C_EncounterJournal.SetSlotFilter(filterSlot: ItemSlotFilterType)
```
Flags: secret args only when untainted

#### C_EncounterJournal.SetTab
```lua
C_EncounterJournal.SetTab(tabIdx: number)
```
Flags: restricted, secret args only when untainted

#### C_EncounterJournal.StartArathiRPE
```lua
C_EncounterJournal.StartArathiRPE()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `EJ_DIFFICULTY_UPDATE` | difficultyID | ✅ | ✅ |  |
| `EJ_LOOT_DATA_RECIEVED` | itemID | ✅ | ✅ | unique |
| `SHOW_JOURNEYS_UI` | factionID | ✅ | ✅ |  |

## Tables (enums and structures)

### DungeonEntranceMapInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | number |  |
| `position` | Vector2DMixin |  |
| `name` | cstring |  |
| `description` | cstring |  |
| `atlasName` | string |  |
| `journalInstanceID` | number |  |

### EncounterJournalItemInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `itemID` | number |  |
| `encounterID` | number? |  |
| `name` | string? |  |
| `itemQuality` | string? |  |
| `filterType` | ItemSlotFilterType? |  |
| `icon` | fileID? |  |
| `slot` | string? |  |
| `armorType` | string? |  |
| `link` | string? |  |
| `handError` | bool? |  |
| `weaponTypeError` | bool? |  |
| `displayAsPerPlayerLoot` | bool? |  |
| `displayAsVeryRare` | bool? |  |
| `displayAsExtremelyRare` | bool? |  |
| `displaySeasonID` | number? |  |

### EncounterJournalMapEncounterInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `encounterID` | number |  |
| `mapX` | number |  |
| `mapY` | number |  |

### EncounterJournalSectionInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `spellID` | number |  |
| `title` | cstring |  |
| `description` | string? |  |
| `headerType` | number |  |
| `abilityIcon` | fileID |  |
| `creatureDisplayID` | number |  |
| `uiModelSceneID` | number |  |
| `siblingSectionID` | number? |  |
| `firstChildSectionID` | number? |  |
| `filteredByDifficulty` | bool |  |
| `link` | string |  |
| `startsOpen` | bool |  |

### ItemSlotFilterType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Head` | ItemSlotFilterType | = 0 |
| `Neck` | ItemSlotFilterType | = 1 |
| `Shoulder` | ItemSlotFilterType | = 2 |
| `Cloak` | ItemSlotFilterType | = 3 |
| `Chest` | ItemSlotFilterType | = 4 |
| `Wrist` | ItemSlotFilterType | = 5 |
| `Hand` | ItemSlotFilterType | = 6 |
| `Waist` | ItemSlotFilterType | = 7 |
| `Legs` | ItemSlotFilterType | = 8 |
| `Feet` | ItemSlotFilterType | = 9 |
| `MainHand` | ItemSlotFilterType | = 10 |
| `OffHand` | ItemSlotFilterType | = 11 |
| `Finger` | ItemSlotFilterType | = 12 |
| `Trinket` | ItemSlotFilterType | = 13 |
| `Other` | ItemSlotFilterType | = 14 |
| `NoFilter` | ItemSlotFilterType | = 15 |

