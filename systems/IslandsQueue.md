# IslandsQueue (`C_IslandsQueue`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_IslandsQueue.CloseIslandsQueueScreen()` |  | ✅ | ✅ |  |
| `C_IslandsQueue.GetIslandDifficultyInfo()` | islandDifficultyInfo | ✅ | ✅ |  |
| `C_IslandsQueue.GetIslandsMaxGroupSize()` | maxGroupSize | ✅ | ✅ |  |
| `C_IslandsQueue.GetIslandsWeeklyQuestID()` | questID | ✅ | ✅ |  |
| `C_IslandsQueue.QueueForIsland(difficultyID)` |  | ✅ | ✅ |  |
| `C_IslandsQueue.RequestPreloadRewardData(questId)` |  | ✅ | ✅ |  |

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

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ISLANDS_QUEUE_CLOSE` |  | ✅ | ✅ |  |
| `ISLANDS_QUEUE_OPEN` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### IslandsQueueDifficultyInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `difficultyId` | number |  |
| `previewRewardQuestId` | number |  |

