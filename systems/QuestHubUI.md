# QuestHubUI (`C_QuestHub`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_QuestHub.IsAreaPOICurrentlyRelatedToHub(areaPoiID, hubAreaPoiID)` | isRelated |  |
| `C_QuestHub.IsQuestCurrentlyRelatedToHub(questID, hubAreaPoiID)` | isRelated |  |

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

