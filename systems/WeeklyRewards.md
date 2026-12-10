# WeeklyRewards (`C_WeeklyRewards`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_WeeklyRewards.AreRewardsForCurrentRewardPeriod()` | isCurrentPeriod | ✅ | ✅ |  |
| `C_WeeklyRewards.CanClaimRewards()` | canClaimRewards | ✅ | ✅ |  |
| `C_WeeklyRewards.ClaimReward(id)` |  | ✅ | ✅ |  |
| `C_WeeklyRewards.CloseInteraction()` |  | ✅ | ✅ |  |
| `C_WeeklyRewards.GetActivities([type])` | activities | ✅ | ✅ |  |
| `C_WeeklyRewards.GetActivityEncounterInfo(type, index)` | info | ✅ | ✅ |  |
| `C_WeeklyRewards.GetConquestWeeklyProgress()` | weeklyProgress | ✅ | ✅ |  |
| `C_WeeklyRewards.GetDifficultyIDForActivityTier(activityTierID)` | difficultyID | ✅ | ✅ |  |
| `C_WeeklyRewards.GetExampleRewardItemHyperlinks(id)` | hyperlink, upgradeHyperlink | ✅ | ✅ |  |
| `C_WeeklyRewards.GetItemHyperlink(itemDBID)` | hyperlink | ✅ | ✅ |  |
| `C_WeeklyRewards.GetNextActivitiesIncrease(activityTierID, level)` | hasSeasonData, nextActivityTierID, nextLevel, itemLevel | ✅ | ✅ |  |
| `C_WeeklyRewards.GetNextMythicPlusIncrease(mythicPlusLevel)` | hasSeasonData, nextMythicPlusLevel, itemLevel | ✅ | ✅ |  |
| `C_WeeklyRewards.GetNumCompletedDungeonRuns()` | numHeroic, numMythic, numMythicPlus | ✅ | ✅ |  |
| `C_WeeklyRewards.GetSortedProgressForActivity(type, combineSharedDifficulty)` | progress | ✅ | ✅ |  |
| `C_WeeklyRewards.HasAvailableRewards()` | hasAvailableRewards | ✅ | ✅ |  |
| `C_WeeklyRewards.HasGeneratedRewards()` | hasGeneratedRewards | ✅ | ✅ |  |
| `C_WeeklyRewards.HasInteraction()` | isInteracting | ✅ | ✅ |  |
| `C_WeeklyRewards.IsWeeklyChestRetired()` | isRetired | ✅ | ✅ |  |
| `C_WeeklyRewards.OnUIInteract()` |  | ✅ | ✅ |  |
| `C_WeeklyRewards.ShouldShowFinalRetirementMessage()` | showRetirementMessage | ✅ | ✅ |  |
| `C_WeeklyRewards.ShouldShowRetirementMessage()` | showRetirementMessage | ✅ | ✅ |  |

### Signatures

#### C_WeeklyRewards.AreRewardsForCurrentRewardPeriod
```lua
C_WeeklyRewards.AreRewardsForCurrentRewardPeriod() -> isCurrentPeriod: bool
```

#### C_WeeklyRewards.CanClaimRewards
```lua
C_WeeklyRewards.CanClaimRewards() -> canClaimRewards: bool
```

#### C_WeeklyRewards.ClaimReward
```lua
C_WeeklyRewards.ClaimReward(id: number)
```
Flags: secret args only when untainted

#### C_WeeklyRewards.CloseInteraction
```lua
C_WeeklyRewards.CloseInteraction()
```

#### C_WeeklyRewards.GetActivities
```lua
C_WeeklyRewards.GetActivities(type: WeeklyRewardChestThresholdType?) -> activities: WeeklyRewardActivityInfo[]
```
Flags: secret args only when untainted

#### C_WeeklyRewards.GetActivityEncounterInfo
```lua
C_WeeklyRewards.GetActivityEncounterInfo(type: WeeklyRewardChestThresholdType, index: luaIndex) -> info: WeeklyRewardActivityEncounterInfo[]
```
Flags: secret args only when untainted

#### C_WeeklyRewards.GetConquestWeeklyProgress
```lua
C_WeeklyRewards.GetConquestWeeklyProgress() -> weeklyProgress: ConquestWeeklyProgress
```

#### C_WeeklyRewards.GetDifficultyIDForActivityTier
```lua
C_WeeklyRewards.GetDifficultyIDForActivityTier(activityTierID: number) -> difficultyID: number
```
Flags: secret args only when untainted

#### C_WeeklyRewards.GetExampleRewardItemHyperlinks
```lua
C_WeeklyRewards.GetExampleRewardItemHyperlinks(id: number) -> hyperlink: string, upgradeHyperlink: string
```
Flags: secret args only when untainted

#### C_WeeklyRewards.GetItemHyperlink
```lua
C_WeeklyRewards.GetItemHyperlink(itemDBID: WeeklyRewardItemDBID) -> hyperlink: cstring
```
Flags: secret args only when untainted

#### C_WeeklyRewards.GetNextActivitiesIncrease
```lua
C_WeeklyRewards.GetNextActivitiesIncrease(activityTierID: number, level: number) -> hasSeasonData: bool, nextActivityTierID: number?, nextLevel: number?, itemLevel: number?
```
Flags: secret args only when untainted

#### C_WeeklyRewards.GetNextMythicPlusIncrease
```lua
C_WeeklyRewards.GetNextMythicPlusIncrease(mythicPlusLevel: number) -> hasSeasonData: bool, nextMythicPlusLevel: number?, itemLevel: number?
```
Flags: secret args only when untainted

#### C_WeeklyRewards.GetNumCompletedDungeonRuns
```lua
C_WeeklyRewards.GetNumCompletedDungeonRuns() -> numHeroic: number, numMythic: number, numMythicPlus: number
```

#### C_WeeklyRewards.GetSortedProgressForActivity
```lua
C_WeeklyRewards.GetSortedProgressForActivity(type: WeeklyRewardChestThresholdType, combineSharedDifficulty: bool) -> progress: WeeklyRewardActivityTierProgress[]
```
Flags: secret args only when untainted

#### C_WeeklyRewards.HasAvailableRewards
```lua
C_WeeklyRewards.HasAvailableRewards() -> hasAvailableRewards: bool
```

#### C_WeeklyRewards.HasGeneratedRewards
```lua
C_WeeklyRewards.HasGeneratedRewards() -> hasGeneratedRewards: bool
```

#### C_WeeklyRewards.HasInteraction
```lua
C_WeeklyRewards.HasInteraction() -> isInteracting: bool
```

#### C_WeeklyRewards.IsWeeklyChestRetired
```lua
C_WeeklyRewards.IsWeeklyChestRetired() -> isRetired: bool
```

#### C_WeeklyRewards.OnUIInteract
```lua
C_WeeklyRewards.OnUIInteract()
```

#### C_WeeklyRewards.ShouldShowFinalRetirementMessage
```lua
C_WeeklyRewards.ShouldShowFinalRetirementMessage() -> showRetirementMessage: bool
```

#### C_WeeklyRewards.ShouldShowRetirementMessage
```lua
C_WeeklyRewards.ShouldShowRetirementMessage() -> showRetirementMessage: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `WEEKLY_REWARDS_ITEM_CHANGED` |  | ✅ | ✅ |  |
| `WEEKLY_REWARDS_UPDATE` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### ConquestProgressBarDisplayType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `FirstChest` | ConquestProgressBarDisplayType | = 0 |
| `AdditionalChest` | ConquestProgressBarDisplayType | = 1 |
| `Seasonal` | ConquestProgressBarDisplayType | = 2 |

### ConquestWeeklyProgress (Structure)
| Field | Type | Notes |
|---|---|---|
| `progress` | number |  |
| `maxProgress` | number |  |
| `displayType` | ConquestProgressBarDisplayType |  |
| `unlocksCompleted` | number |  |
| `maxUnlocks` | number |  |
| `sampleItemHyperlink` | string |  |

### WeeklyRewardActivityEncounterInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `encounterID` | number |  |
| `bestDifficulty` | number |  |
| `uiOrder` | number |  |
| `instanceID` | number |  |

### WeeklyRewardActivityInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `type` | WeeklyRewardChestThresholdType |  |
| `index` | luaIndex |  |
| `threshold` | number |  |
| `progress` | number |  |
| `id` | number |  |
| `activityTierID` | number |  |
| `level` | number |  |
| `claimID` | number? |  |
| `raidString` | cstring? |  |
| `rewards` | WeeklyRewardActivityRewardInfo[] |  |

### WeeklyRewardActivityRewardInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `type` | CachedRewardType |  |
| `id` | number |  |
| `quantity` | number |  |
| `itemDBID` | WeeklyRewardItemDBID? |  |

### WeeklyRewardActivityTierProgress (Structure)
| Field | Type | Notes |
|---|---|---|
| `activityTierID` | number |  |
| `difficulty` | number |  |
| `numPoints` | number |  |

