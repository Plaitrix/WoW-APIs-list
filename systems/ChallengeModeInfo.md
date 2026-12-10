# ChallengeModeInfo (`C_ChallengeMode`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ChallengeMode.CanUseKeystoneInCurrentMap(itemLocation)` | canUse | ✅ | ✅ |  |
| `C_ChallengeMode.ClearKeystone()` |  | ✅ | ✅ |  |
| `C_ChallengeMode.CloseKeystoneFrame()` |  | ✅ | ✅ |  |
| `C_ChallengeMode.GetActiveChallengeMapID()` | mapChallengeModeID | ✅ | ✅ |  |
| `C_ChallengeMode.GetActiveKeystoneInfo()` | activeKeystoneLevel, activeAffixIDs, wasActiveKeystoneCharged | ✅ | ✅ |  |
| `C_ChallengeMode.GetAffixInfo(affixID)` | name, description, filedataid | ✅ | ✅ |  |
| `C_ChallengeMode.GetChallengeCompletionInfo()` | info | ✅ | ✅ |  |
| `C_ChallengeMode.GetDeathCount()` | numDeaths, timeLost | ✅ | ✅ |  |
| `C_ChallengeMode.GetDungeonScoreRarityColor(dungeonScore)` | scoreColor | ✅ | ✅ |  |
| `C_ChallengeMode.GetGuildLeaders()` | topAttempt | ✅ | ✅ |  |
| `C_ChallengeMode.GetKeystoneLevelRarityColor(level)` | levelScore | ✅ | ✅ |  |
| `C_ChallengeMode.GetLeaverPenaltyWarningTimeLeft()` | timeLeftSeconds | ✅ | ✅ |  |
| `C_ChallengeMode.GetMapScoreInfo()` | displayScores | ✅ | ✅ |  |
| `C_ChallengeMode.GetMapTable()` | mapChallengeModeIDs | ✅ | ✅ |  |
| `C_ChallengeMode.GetMapUIInfo(mapChallengeModeID)` | name, id, timeLimit, texture, backgroundTexture, mapID | ✅ | ✅ |  |
| `C_ChallengeMode.GetOverallDungeonScore()` | overallDungeonScore | ✅ | ✅ |  |
| `C_ChallengeMode.GetPowerLevelDamageHealthMod(powerLevel)` | damageMod, healthMod | ✅ | ✅ |  |
| `C_ChallengeMode.GetSlottedKeystoneInfo()` | mapChallengeModeID, affixIDs, keystoneLevel | ✅ | ✅ |  |
| `C_ChallengeMode.GetSpecificDungeonOverallScoreRarityColor(specificDungeonOverallScore)` | specificDungeonOverallScoreColor | ✅ | ✅ |  |
| `C_ChallengeMode.GetSpecificDungeonScoreRarityColor(specificDungeonScore)` | specificDungeonScoreColor | ✅ | ✅ |  |
| `C_ChallengeMode.GetStartTime()` | startTime | ✅ | ✅ |  |
| `C_ChallengeMode.HasSlottedKeystone()` | hasSlottedKeystone | ✅ | ✅ |  |
| `C_ChallengeMode.IsChallengeModeActive()` | challengeModeActive | ✅ | ✅ |  |
| `C_ChallengeMode.IsChallengeModeResettable()` | canReset | ✅ | ✅ |  |
| `C_ChallengeMode.RemoveKeystone()` | removalSuccessful | ✅ | ✅ |  |
| `C_ChallengeMode.RequestLeaders(mapChallengeModeID)` |  | ✅ | ✅ |  |
| `C_ChallengeMode.Reset()` |  | ✅ | ✅ |  |
| `C_ChallengeMode.SlotKeystone()` |  | ✅ | ✅ |  |
| `C_ChallengeMode.StartChallengeMode()` | success | ✅ | ✅ |  |

### Signatures

#### C_ChallengeMode.CanUseKeystoneInCurrentMap
```lua
C_ChallengeMode.CanUseKeystoneInCurrentMap(itemLocation: ItemLocationMixin) -> canUse: bool
```
Flags: secret args only when untainted

#### C_ChallengeMode.ClearKeystone
```lua
C_ChallengeMode.ClearKeystone()
```

#### C_ChallengeMode.CloseKeystoneFrame
```lua
C_ChallengeMode.CloseKeystoneFrame()
```

#### C_ChallengeMode.GetActiveChallengeMapID
```lua
C_ChallengeMode.GetActiveChallengeMapID() -> mapChallengeModeID: number?
```

#### C_ChallengeMode.GetActiveKeystoneInfo
```lua
C_ChallengeMode.GetActiveKeystoneInfo() -> activeKeystoneLevel: number, activeAffixIDs: number[], wasActiveKeystoneCharged: bool
```

#### C_ChallengeMode.GetAffixInfo
```lua
C_ChallengeMode.GetAffixInfo(affixID: number) -> name: cstring, description: cstring, filedataid: number
```
Flags: secret args only when untainted

#### C_ChallengeMode.GetChallengeCompletionInfo
```lua
C_ChallengeMode.GetChallengeCompletionInfo() -> info: ChallengeCompletionInfo
```

#### C_ChallengeMode.GetDeathCount
```lua
C_ChallengeMode.GetDeathCount() -> numDeaths: number, timeLost: number
```

#### C_ChallengeMode.GetDungeonScoreRarityColor
> Returns a color value from the passed in overall season M+ rating.
```lua
C_ChallengeMode.GetDungeonScoreRarityColor(dungeonScore: number) -> scoreColor: ColorMixin
```
Flags: secret args only when untainted

#### C_ChallengeMode.GetGuildLeaders
```lua
C_ChallengeMode.GetGuildLeaders() -> topAttempt: ChallengeModeGuildTopAttempt[]
```

#### C_ChallengeMode.GetKeystoneLevelRarityColor
> Returns a color value from the passed in keystone level.
```lua
C_ChallengeMode.GetKeystoneLevelRarityColor(level: number) -> levelScore: ColorMixin
```
Flags: secret args only when untainted

#### C_ChallengeMode.GetLeaverPenaltyWarningTimeLeft
> Returns how much time is left before player is automatically flagged as a leaver (and removed from the group) for exiting a restricted challenge mode instance
```lua
C_ChallengeMode.GetLeaverPenaltyWarningTimeLeft() -> timeLeftSeconds: number
```

#### C_ChallengeMode.GetMapScoreInfo
```lua
C_ChallengeMode.GetMapScoreInfo() -> displayScores: MythicPlusRatingLinkInfo[]
```

#### C_ChallengeMode.GetMapTable
```lua
C_ChallengeMode.GetMapTable() -> mapChallengeModeIDs: number[]
```

#### C_ChallengeMode.GetMapUIInfo
```lua
C_ChallengeMode.GetMapUIInfo(mapChallengeModeID: number) -> name: cstring, id: number, timeLimit: number, texture: number?, backgroundTexture: number, mapID: number
```
Flags: secret args only when untainted

#### C_ChallengeMode.GetOverallDungeonScore
> Gets the overall season mythic+ rating for the player.
```lua
C_ChallengeMode.GetOverallDungeonScore() -> overallDungeonScore: number
```

#### C_ChallengeMode.GetPowerLevelDamageHealthMod
```lua
C_ChallengeMode.GetPowerLevelDamageHealthMod(powerLevel: number) -> damageMod: number, healthMod: number
```
Flags: secret args only when untainted

#### C_ChallengeMode.GetSlottedKeystoneInfo
```lua
C_ChallengeMode.GetSlottedKeystoneInfo() -> mapChallengeModeID: number, affixIDs: number[], keystoneLevel: number
```

#### C_ChallengeMode.GetSpecificDungeonOverallScoreRarityColor
> Returns a color value from the passed in mythic+ rating from the combined affix scores for a specific dungeon
```lua
C_ChallengeMode.GetSpecificDungeonOverallScoreRarityColor(specificDungeonOverallScore: number) -> specificDungeonOverallScoreColor: ColorMixin
```
Flags: secret args only when untainted

#### C_ChallengeMode.GetSpecificDungeonScoreRarityColor
> Returns a color value from the passed in mythic+ rating for a specific dungeon.
```lua
C_ChallengeMode.GetSpecificDungeonScoreRarityColor(specificDungeonScore: number) -> specificDungeonScoreColor: ColorMixin
```
Flags: secret args only when untainted

#### C_ChallengeMode.GetStartTime
```lua
C_ChallengeMode.GetStartTime() -> startTime: number
```

#### C_ChallengeMode.HasSlottedKeystone
```lua
C_ChallengeMode.HasSlottedKeystone() -> hasSlottedKeystone: bool
```

#### C_ChallengeMode.IsChallengeModeActive
```lua
C_ChallengeMode.IsChallengeModeActive() -> challengeModeActive: bool
```

#### C_ChallengeMode.IsChallengeModeResettable
```lua
C_ChallengeMode.IsChallengeModeResettable() -> canReset: bool
```

#### C_ChallengeMode.RemoveKeystone
```lua
C_ChallengeMode.RemoveKeystone() -> removalSuccessful: bool
```

#### C_ChallengeMode.RequestLeaders
```lua
C_ChallengeMode.RequestLeaders(mapChallengeModeID: number)
```
Flags: secret args only when untainted

#### C_ChallengeMode.Reset
```lua
C_ChallengeMode.Reset()
```

#### C_ChallengeMode.SlotKeystone
```lua
C_ChallengeMode.SlotKeystone()
```

#### C_ChallengeMode.StartChallengeMode
```lua
C_ChallengeMode.StartChallengeMode() -> success: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `CHALLENGE_MODE_COMPLETED` |  | ✅ | ✅ |  |
| `CHALLENGE_MODE_COMPLETED_REWARDS` | mapID, medal, timeMS, money, rewards | ✅ | ✅ |  |
| `CHALLENGE_MODE_DEATH_COUNT_UPDATED` |  | ✅ | ✅ |  |
| `CHALLENGE_MODE_KEYSTONE_RECEPTABLE_OPEN` |  | ✅ | ✅ |  |
| `CHALLENGE_MODE_KEYSTONE_SLOTTED` | keystoneID | ✅ | ✅ |  |
| `CHALLENGE_MODE_LEADERBOARD_RESULT` | mapID, challengeModeID, page, results | ✅ | ✅ |  |
| `CHALLENGE_MODE_LEADERS_UPDATE` |  | ✅ | ✅ |  |
| `CHALLENGE_MODE_LEAVER_TIMER_ENDED` |  | ✅ | ✅ |  |
| `CHALLENGE_MODE_LEAVER_TIMER_STARTED` |  | ✅ | ✅ |  |
| `CHALLENGE_MODE_MAPS_UPDATE` |  | ✅ | ✅ |  |
| `CHALLENGE_MODE_MEMBER_INFO_UPDATED` |  | ✅ | ✅ |  |
| `CHALLENGE_MODE_NEW_RECORD` | mapID, timeMS, medal | ✅ | ✅ |  |
| `CHALLENGE_MODE_RESET` | mapID | ✅ | ✅ |  |
| `CHALLENGE_MODE_START` | mapID | ✅ | ✅ |  |

## Tables (enums and structures)

### ChallengeCompletionInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | number | default 0 |
| `level` | number | default 0 |
| `time` | number | default 0 |
| `onTime` | bool | default False |
| `keystoneUpgradeLevels` | number | default 0 |
| `practiceRun` | bool | default False |
| `oldOverallDungeonScore` | number? |  |
| `newOverallDungeonScore` | number? |  |
| `isMapRecord` | bool | default False |
| `isAffixRecord` | bool | default False |
| `isEligibleForScore` | bool | default False |
| `members` | ChallengeModeCompletionMemberInfo[] |  |

### ChallengeModeBestTime (Structure)
| Field | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | number |  |
| `durationMs` | number |  |
| `members` | ChallengeModeBestTimeMember[] |  |

### ChallengeModeBestTimeMember (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `classFileName` | cstring |  |
| `className` | cstring |  |
| `specializationID` | number |  |

### ChallengeModeCompletionMemberInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `memberGUID` | WOWGUID |  |
| `name` | string |  |

### ChallengeModeGuildAttemptMember (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `classFileName` | cstring |  |

### ChallengeModeGuildTopAttempt (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `classFileName` | cstring |  |
| `keystoneLevel` | number |  |
| `mapChallengeModeID` | number |  |
| `isYou` | bool |  |
| `members` | ChallengeModeGuildAttemptMember[] |  |

### ChallengeModeReward (Structure)
| Field | Type | Notes |
|---|---|---|
| `rewardID` | number |  |
| `displayInfoID` | number |  |
| `quantity` | number |  |
| `isCurrency` | bool |  |

