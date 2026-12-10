# QuestTaskInfo (`C_TaskQuest`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_TaskQuest.DoesMapShowTaskQuestObjectives(uiMapID)` | showsTaskQuestObjectives | ✅ | ✅ |  |
| `C_TaskQuest.GetQuestInfoByQuestID(questID)` | questTitle, factionID, capped, displayAsObjective | ✅ | ✅ |  |
| `C_TaskQuest.GetQuestLocation(questID, uiMapID)` | locationX, locationY | ✅ | ✅ |  |
| `C_TaskQuest.GetQuestProgressBarInfo(questID)` | progress | ✅ | ✅ |  |
| `C_TaskQuest.GetQuestTimeLeftMinutes(questID)` | minutesLeft | ✅ | ✅ |  |
| `C_TaskQuest.GetQuestTimeLeftSeconds(questID)` | secondsLeft | ✅ | ✅ |  |
| `C_TaskQuest.GetQuestUIWidgetSetByType(questID, type)` | widgetSet | ✅ | ✅ |  |
| `C_TaskQuest.GetQuestZoneID(questID)` | uiMapID | ✅ | ✅ |  |
| `C_TaskQuest.GetQuestsOnMap(uiMapID)` | taskPOIs | ✅ | ✅ |  |
| `C_TaskQuest.GetThreatQuests()` | quests | ✅ | ✅ |  |
| `C_TaskQuest.IsActive(questID)` | active | ✅ | ✅ |  |
| `C_TaskQuest.RequestPreloadRewardData(questID)` |  | ✅ | ✅ |  |

### Signatures

#### C_TaskQuest.DoesMapShowTaskQuestObjectives
```lua
C_TaskQuest.DoesMapShowTaskQuestObjectives(uiMapID: number) -> showsTaskQuestObjectives: bool
```
Flags: secret args only when untainted

#### C_TaskQuest.GetQuestInfoByQuestID
```lua
C_TaskQuest.GetQuestInfoByQuestID(questID: number) -> questTitle: cstring, factionID: number?, capped: bool?, displayAsObjective: bool?
```
Flags: secret args only when untainted

#### C_TaskQuest.GetQuestLocation
```lua
C_TaskQuest.GetQuestLocation(questID: number, uiMapID: number) -> locationX: number, locationY: number
```
Flags: secret args only when untainted

#### C_TaskQuest.GetQuestProgressBarInfo
```lua
C_TaskQuest.GetQuestProgressBarInfo(questID: number) -> progress: number
```
Flags: secret args only when untainted

#### C_TaskQuest.GetQuestTimeLeftMinutes
```lua
C_TaskQuest.GetQuestTimeLeftMinutes(questID: number) -> minutesLeft: number
```
Flags: secret args only when untainted

#### C_TaskQuest.GetQuestTimeLeftSeconds
```lua
C_TaskQuest.GetQuestTimeLeftSeconds(questID: number) -> secondsLeft: number
```
Flags: secret args only when untainted

#### C_TaskQuest.GetQuestUIWidgetSetByType
```lua
C_TaskQuest.GetQuestUIWidgetSetByType(questID: number, type: MapIconUIWidgetSetType) -> widgetSet: number
```
Flags: secret args only when untainted

#### C_TaskQuest.GetQuestZoneID
```lua
C_TaskQuest.GetQuestZoneID(questID: number) -> uiMapID: number
```
Flags: secret args only when untainted

#### C_TaskQuest.GetQuestsOnMap
```lua
C_TaskQuest.GetQuestsOnMap(uiMapID: number) -> taskPOIs: QuestPOIMapInfo[]
```
Flags: secret args only when untainted

#### C_TaskQuest.GetThreatQuests
```lua
C_TaskQuest.GetThreatQuests() -> quests: number[]
```

#### C_TaskQuest.IsActive
```lua
C_TaskQuest.IsActive(questID: number) -> active: bool
```
Flags: secret args only when untainted

#### C_TaskQuest.RequestPreloadRewardData
```lua
C_TaskQuest.RequestPreloadRewardData(questID: number)
```
Flags: secret args only when untainted

