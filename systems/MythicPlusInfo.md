# MythicPlusInfo (`C_MythicPlus`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_MythicPlus.GetCurrentAffixes()` | affixIDs | ✅ | ✅ |  |
| `C_MythicPlus.GetCurrentSeason()` | seasonID | ✅ | ✅ |  |
| `C_MythicPlus.GetCurrentSeasonValues()` | displaySeasonID, milestoneSeasonID, rewardSeasonID | ✅ | ✅ |  |
| `C_MythicPlus.GetCurrentUIDisplaySeason()` | seasonID | ✅ | ✅ |  |
| `C_MythicPlus.GetEndOfRunGearSequenceLevel(keystoneLevel)` | sequenceLevel | ✅ | ✅ |  |
| `C_MythicPlus.GetLastWeeklyBestInformation()` | challengeMapId, level | ✅ | ✅ |  |
| `C_MythicPlus.GetOwnedKeystoneChallengeMapID()` | challengeMapID | ✅ | ✅ |  |
| `C_MythicPlus.GetOwnedKeystoneLevel()` | keyStoneLevel | ✅ | ✅ |  |
| `C_MythicPlus.GetOwnedKeystoneMapID()` | mapID | ✅ | ✅ |  |
| `C_MythicPlus.GetRewardLevelForDifficultyLevel(difficultyLevel)` | weeklyRewardLevel, endOfRunRewardLevel | ✅ | ✅ |  |
| `C_MythicPlus.GetRewardLevelFromKeystoneLevel(keystoneLevel)` | rewardLevel | ✅ | ✅ |  |
| `C_MythicPlus.GetRunHistory(includePreviousWeeks, includeIncompleteRuns, currentSeasonOnly)` | runs | ✅ | ✅ |  |
| `C_MythicPlus.GetSeasonBestAffixScoreInfoForMap(mapChallengeModeID)` | affixScores, bestOverAllScore | ✅ | ✅ |  |
| `C_MythicPlus.GetSeasonBestForMap(mapChallengeModeID)` | intimeInfo, overtimeInfo | ✅ | ✅ |  |
| `C_MythicPlus.GetSeasonBestMythicRatingFromThisExpansion()` | bestSeasonScore, bestSeason | ✅ | ✅ |  |
| `C_MythicPlus.GetWeeklyBestForMap(mapChallengeModeID)` | durationSec, level, completionDate, affixIDs, members, dungeonScore | ✅ | ✅ |  |
| `C_MythicPlus.GetWeeklyChestRewardLevel()` | currentWeekBestLevel, weeklyRewardLevel, nextDifficultyWeeklyRewardLevel, nextBestLevel | ✅ | ✅ |  |
| `C_MythicPlus.IsMythicPlusActive()` | isMythicPlusActive | ✅ | ✅ |  |
| `C_MythicPlus.RequestCurrentAffixes()` |  | ✅ | ✅ |  |
| `C_MythicPlus.RequestMapInfo()` |  | ✅ | ✅ |  |
| `C_MythicPlus.RequestRewards()` |  | ✅ | ✅ |  |

### Signatures

#### C_MythicPlus.GetCurrentAffixes
```lua
C_MythicPlus.GetCurrentAffixes() -> affixIDs: MythicPlusKeystoneAffix[]
```

#### C_MythicPlus.GetCurrentSeason
```lua
C_MythicPlus.GetCurrentSeason() -> seasonID: number
```

#### C_MythicPlus.GetCurrentSeasonValues
```lua
C_MythicPlus.GetCurrentSeasonValues() -> displaySeasonID: number, milestoneSeasonID: number, rewardSeasonID: number
```

#### C_MythicPlus.GetCurrentUIDisplaySeason
```lua
C_MythicPlus.GetCurrentUIDisplaySeason() -> seasonID: number?
```

#### C_MythicPlus.GetEndOfRunGearSequenceLevel
```lua
C_MythicPlus.GetEndOfRunGearSequenceLevel(keystoneLevel: number) -> sequenceLevel: number?
```
Flags: secret args only when untainted

#### C_MythicPlus.GetLastWeeklyBestInformation
```lua
C_MythicPlus.GetLastWeeklyBestInformation() -> challengeMapId: number, level: number
```

#### C_MythicPlus.GetOwnedKeystoneChallengeMapID
```lua
C_MythicPlus.GetOwnedKeystoneChallengeMapID() -> challengeMapID: number
```

#### C_MythicPlus.GetOwnedKeystoneLevel
```lua
C_MythicPlus.GetOwnedKeystoneLevel() -> keyStoneLevel: number
```

#### C_MythicPlus.GetOwnedKeystoneMapID
```lua
C_MythicPlus.GetOwnedKeystoneMapID() -> mapID: number
```

#### C_MythicPlus.GetRewardLevelForDifficultyLevel
```lua
C_MythicPlus.GetRewardLevelForDifficultyLevel(difficultyLevel: number) -> weeklyRewardLevel: number, endOfRunRewardLevel: number
```
Flags: secret args only when untainted

#### C_MythicPlus.GetRewardLevelFromKeystoneLevel
```lua
C_MythicPlus.GetRewardLevelFromKeystoneLevel(keystoneLevel: number) -> rewardLevel: number?
```
Flags: secret args only when untainted

#### C_MythicPlus.GetRunHistory
```lua
C_MythicPlus.GetRunHistory(includePreviousWeeks: bool, includeIncompleteRuns: bool, currentSeasonOnly: bool) -> runs: MythicPlusRunInfo[]
```
Flags: secret args only when untainted

#### C_MythicPlus.GetSeasonBestAffixScoreInfoForMap
> Gets the active players best runs by the seasonal tracked affixes as well as their overall score for the current season.
```lua
C_MythicPlus.GetSeasonBestAffixScoreInfoForMap(mapChallengeModeID: number) -> affixScores: MythicPlusAffixScoreInfo[], bestOverAllScore: number
```
Flags: secret args only when untainted

#### C_MythicPlus.GetSeasonBestForMap
```lua
C_MythicPlus.GetSeasonBestForMap(mapChallengeModeID: number) -> intimeInfo: MapSeasonBestInfo?, overtimeInfo: MapSeasonBestInfo?
```
Flags: secret args only when untainted

#### C_MythicPlus.GetSeasonBestMythicRatingFromThisExpansion
```lua
C_MythicPlus.GetSeasonBestMythicRatingFromThisExpansion() -> bestSeasonScore: number, bestSeason: number
```

#### C_MythicPlus.GetWeeklyBestForMap
```lua
C_MythicPlus.GetWeeklyBestForMap(mapChallengeModeID: number) -> durationSec: number, level: number, completionDate: CalendarTime, affixIDs: number[], members: MythicPlusMember[], dungeonScore: number
```
Flags: secret args only when untainted

#### C_MythicPlus.GetWeeklyChestRewardLevel
```lua
C_MythicPlus.GetWeeklyChestRewardLevel() -> currentWeekBestLevel: number, weeklyRewardLevel: number, nextDifficultyWeeklyRewardLevel: number, nextBestLevel: number
```

#### C_MythicPlus.IsMythicPlusActive
```lua
C_MythicPlus.IsMythicPlusActive() -> isMythicPlusActive: bool
```

#### C_MythicPlus.RequestCurrentAffixes
```lua
C_MythicPlus.RequestCurrentAffixes()
```

#### C_MythicPlus.RequestMapInfo
```lua
C_MythicPlus.RequestMapInfo()
```

#### C_MythicPlus.RequestRewards
```lua
C_MythicPlus.RequestRewards()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `MYTHIC_PLUS_CURRENT_AFFIX_UPDATE` |  | ✅ | ✅ |  |
| `MYTHIC_PLUS_NEW_WEEKLY_RECORD` | mapChallengeModeID, completionMilliseconds, level | ✅ | ✅ |  |

## Tables (enums and structures)

### MapSeasonBestInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `durationSec` | number |  |
| `level` | number |  |
| `completionDate` | CalendarTime |  |
| `affixIDs` | number[] |  |
| `members` | MythicPlusMember[] |  |
| `dungeonScore` | number |  |

### MythicPlusDate (Structure)
| Field | Type | Notes |
|---|---|---|
| `year` | number |  |
| `month` | number |  |
| `day` | number |  |
| `hour` | number |  |
| `minute` | number |  |
| `weekday` | luaIndex |  |

### MythicPlusKeystoneAffix (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | number |  |
| `seasonID` | number |  |

### MythicPlusMember (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string? |  |
| `specID` | number |  |
| `classID` | number |  |

### MythicPlusRunInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | number |  |
| `level` | number |  |
| `thisWeek` | bool |  |
| `completed` | bool |  |
| `runScore` | number |  |
| `durationSec` | number |  |
| `completionDate` | CalendarTime |  |
| `season` | number |  |

### SeasonTimeInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `bestTime` | number |  |
| `lastTime` | number |  |
| `medal` | number |  |

