# QuestLineUI (`C_QuestLine`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_QuestLine.GetAvailableQuestLines(uiMapID)` | questLines | ✅ | ✅ |  |
| `C_QuestLine.GetForceVisibleQuests(uiMapID)` | questIDs | ✅ | ✅ |  |
| `C_QuestLine.GetQuestLineInfo(questID, [uiMapID], displayableOnly)` | questLineInfo | ✅ | ✅ |  |
| `C_QuestLine.GetQuestLineQuests(questLineID)` | questIDs | ✅ | ✅ |  |
| `C_QuestLine.IsComplete(questLineID)` | isComplete | ✅ | ✅ |  |
| `C_QuestLine.QuestLineIgnoresAccountCompletedFiltering(uiMapID, questLineID)` | questLineIgnoresAccountCompletedFiltering | ✅ | ✅ |  |
| `C_QuestLine.RequestQuestLinesForMap(uiMapID)` |  | ✅ | ✅ |  |

### Signatures

#### C_QuestLine.GetAvailableQuestLines
```lua
C_QuestLine.GetAvailableQuestLines(uiMapID: number) -> questLines: QuestLineInfo[]
```
Flags: secret args only when untainted

#### C_QuestLine.GetForceVisibleQuests
```lua
C_QuestLine.GetForceVisibleQuests(uiMapID: number) -> questIDs: number[]
```
Flags: secret args only when untainted

#### C_QuestLine.GetQuestLineInfo
```lua
C_QuestLine.GetQuestLineInfo(questID: number, uiMapID: number?, displayableOnly: bool) -> questLineInfo: QuestLineInfo?
```
Flags: secret args only when untainted

#### C_QuestLine.GetQuestLineQuests
```lua
C_QuestLine.GetQuestLineQuests(questLineID: number) -> questIDs: number[]
```
Flags: secret args only when untainted

#### C_QuestLine.IsComplete
```lua
C_QuestLine.IsComplete(questLineID: number) -> isComplete: bool
```
Flags: secret args only when untainted

#### C_QuestLine.QuestLineIgnoresAccountCompletedFiltering
```lua
C_QuestLine.QuestLineIgnoresAccountCompletedFiltering(uiMapID: number, questLineID: number) -> questLineIgnoresAccountCompletedFiltering: bool
```
Flags: secret args only when untainted

#### C_QuestLine.RequestQuestLinesForMap
```lua
C_QuestLine.RequestQuestLinesForMap(uiMapID: number)
```
Flags: secret args only when untainted

## Tables (enums and structures)

### QuestLineFloorLocation (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Above` | QuestLineFloorLocation | = 0 |
| `Below` | QuestLineFloorLocation | = 1 |
| `Same` | QuestLineFloorLocation | = 2 |

### QuestLineInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `questLineName` | cstring |  |
| `questName` | cstring |  |
| `questLineID` | number |  |
| `questID` | number |  |
| `x` | number |  |
| `y` | number |  |
| `isHidden` | bool |  |
| `isLegendary` | bool |  |
| `isLocalStory` | bool |  |
| `isDaily` | bool |  |
| `isCampaign` | bool |  |
| `isImportant` | bool |  |
| `isAccountCompleted` | bool |  |
| `isCombatAllyQuest` | bool |  |
| `isMeta` | bool |  |
| `inProgress` | bool |  |
| `isQuestStart` | bool |  |
| `floorLocation` | QuestLineFloorLocation |  |
| `startMapID` | number |  |

