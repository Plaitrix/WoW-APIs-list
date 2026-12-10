# IslandsQueue (`C_IslandsQueue`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_IslandsQueue.CloseIslandsQueueScreen()` |  |  |
| `C_IslandsQueue.GetIslandDifficultyInfo()` | islandDifficultyInfo |  |
| `C_IslandsQueue.GetIslandsMaxGroupSize()` | maxGroupSize |  |
| `C_IslandsQueue.GetIslandsWeeklyQuestID()` | questID |  |
| `C_IslandsQueue.QueueForIsland(difficultyID)` |  |  |
| `C_IslandsQueue.RequestPreloadRewardData(questId)` |  |  |

### Signatures

#### C_IslandsQueue.CloseIslandsQueueScreen
```lua
C_IslandsQueue.CloseIslandsQueueScreen()
```

#### C_IslandsQueue.GetIslandDifficultyInfo
```lua
C_IslandsQueue.GetIslandDifficultyInfo() -> islandDifficultyInfo: IslandsQueueDifficultyInfo[]
```

#### C_IslandsQueue.GetIslandsMaxGroupSize
```lua
C_IslandsQueue.GetIslandsMaxGroupSize() -> maxGroupSize: number
```

#### C_IslandsQueue.GetIslandsWeeklyQuestID
```lua
C_IslandsQueue.GetIslandsWeeklyQuestID() -> questID: number?
```

#### C_IslandsQueue.QueueForIsland
```lua
C_IslandsQueue.QueueForIsland(difficultyID: number)
```
Flags: secret args only when untainted

#### C_IslandsQueue.RequestPreloadRewardData
```lua
C_IslandsQueue.RequestPreloadRewardData(questId: number)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `ISLANDS_QUEUE_CLOSE` |  |  |
| `ISLANDS_QUEUE_OPEN` |  |  |

## Tables (enums and structures)

### IslandsQueueDifficultyInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `difficultyId` | number |  |
| `previewRewardQuestId` | number |  |

