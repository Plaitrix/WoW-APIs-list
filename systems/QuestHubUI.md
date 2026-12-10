# QuestHubUI (`C_QuestHub`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_QuestHub.IsAreaPOICurrentlyRelatedToHub(areaPoiID, hubAreaPoiID)` | isRelated | ✅ | ✅ |  |
| `C_QuestHub.IsQuestCurrentlyRelatedToHub(questID, hubAreaPoiID)` | isRelated | ✅ | ✅ |  |

### Signatures

#### C_QuestHub.IsAreaPOICurrentlyRelatedToHub
```lua
C_QuestHub.IsAreaPOICurrentlyRelatedToHub(areaPoiID: number, hubAreaPoiID: number) -> isRelated: bool
```
Flags: secret args only when untainted

#### C_QuestHub.IsQuestCurrentlyRelatedToHub
```lua
C_QuestHub.IsQuestCurrentlyRelatedToHub(questID: number, hubAreaPoiID: number) -> isRelated: bool
```
Flags: secret args only when untainted

