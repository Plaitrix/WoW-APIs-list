# RecruitAFriend (`C_RecruitAFriend`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_RecruitAFriend.CanSummonFriend(guid)` | canSummon, reason | ✅ | ✅ |  |
| `C_RecruitAFriend.ClaimActivityReward(activityID, acceptanceID)` | success | ✅ | ✅ | restricted |
| `C_RecruitAFriend.ClaimNextReward([rafVersion])` | success | ✅ | ✅ | restricted |
| `C_RecruitAFriend.GenerateRecruitmentLink()` | success | ✅ | ✅ | restricted |
| `C_RecruitAFriend.GetRAFInfo()` | info | ✅ | ✅ |  |
| `C_RecruitAFriend.GetRAFSystemInfo()` | systemInfo | ✅ | ✅ |  |
| `C_RecruitAFriend.GetRecruitActivityRequirementsText(activityID, acceptanceID)` | requirementsText | ✅ | ✅ |  |
| `C_RecruitAFriend.GetRecruitInfo()` | active, faction | ✅ | ✅ |  |
| `C_RecruitAFriend.GetSummonFriendCooldown()` | startTimeSeconds, durationSeconds, enableCooldownTimer | ✅ | ✅ |  |
| `C_RecruitAFriend.IsRecruitAFriendLinked(guid)` | result | ✅ | ✅ |  |
| `C_RecruitAFriend.IsRecruitingEnabled()` | enabled | ✅ | ✅ |  |
| `C_RecruitAFriend.IsSystemEnabled()` | isSystemEnabled | ✅ | ✅ |  |
| `C_RecruitAFriend.IsSystemSupported()` | isSystemSupported | ✅ | ✅ |  |
| `C_RecruitAFriend.RemoveRAFRecruit(wowAccountGUID)` | success | ✅ | ✅ | restricted |
| `C_RecruitAFriend.RequestUpdatedRecruitmentInfo()` | success | ✅ | ✅ | restricted |
| `C_RecruitAFriend.SummonFriend(target, name)` |  | ✅ | ✅ |  |

### Signatures

#### C_RecruitAFriend.CanSummonFriend
```lua
C_RecruitAFriend.CanSummonFriend(guid: WOWGUID) -> canSummon: bool, reason: RecruitAFriendFailure
```
Flags: secret args only when untainted

#### C_RecruitAFriend.ClaimActivityReward
```lua
C_RecruitAFriend.ClaimActivityReward(activityID: number, acceptanceID: RecruitAcceptanceID) -> success: bool
```
Flags: restricted, secret args only when untainted

#### C_RecruitAFriend.ClaimNextReward
```lua
C_RecruitAFriend.ClaimNextReward(rafVersion: RecruitAFriendRewardsVersion?) -> success: bool
```
Flags: restricted, secret args only when untainted

#### C_RecruitAFriend.GenerateRecruitmentLink
```lua
C_RecruitAFriend.GenerateRecruitmentLink() -> success: bool
```
Flags: restricted

#### C_RecruitAFriend.GetRAFInfo
```lua
C_RecruitAFriend.GetRAFInfo() -> info: RafInfo
```

#### C_RecruitAFriend.GetRAFSystemInfo
```lua
C_RecruitAFriend.GetRAFSystemInfo() -> systemInfo: RafSystemInfo
```

#### C_RecruitAFriend.GetRecruitActivityRequirementsText
```lua
C_RecruitAFriend.GetRecruitActivityRequirementsText(activityID: number, acceptanceID: RecruitAcceptanceID) -> requirementsText: string[]
```
Flags: secret args only when untainted

#### C_RecruitAFriend.GetRecruitInfo
```lua
C_RecruitAFriend.GetRecruitInfo() -> active: bool, faction: number
```

#### C_RecruitAFriend.GetSummonFriendCooldown
```lua
C_RecruitAFriend.GetSummonFriendCooldown() -> startTimeSeconds: number, durationSeconds: number, enableCooldownTimer: bool
```

#### C_RecruitAFriend.IsRecruitAFriendLinked
```lua
C_RecruitAFriend.IsRecruitAFriendLinked(guid: WOWGUID) -> result: bool
```
Flags: secret args only when untainted

#### C_RecruitAFriend.IsRecruitingEnabled
```lua
C_RecruitAFriend.IsRecruitingEnabled() -> enabled: bool
```

#### C_RecruitAFriend.IsSystemEnabled
```lua
C_RecruitAFriend.IsSystemEnabled() -> isSystemEnabled: bool
```

#### C_RecruitAFriend.IsSystemSupported
```lua
C_RecruitAFriend.IsSystemSupported() -> isSystemSupported: bool
```

#### C_RecruitAFriend.RemoveRAFRecruit
```lua
C_RecruitAFriend.RemoveRAFRecruit(wowAccountGUID: WOWGUID) -> success: bool
```
Flags: restricted, secret args only when untainted

#### C_RecruitAFriend.RequestUpdatedRecruitmentInfo
```lua
C_RecruitAFriend.RequestUpdatedRecruitmentInfo() -> success: bool
```
Flags: restricted

#### C_RecruitAFriend.SummonFriend
```lua
C_RecruitAFriend.SummonFriend(target: WOWGUID, name: cstring)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `RAF_INFO_UPDATED` | info | ✅ | ✅ |  |
| `RAF_RECRUITING_ENABLED_STATUS` | enabled | ✅ | ✅ |  |
| `RAF_REWARD_CLAIM_FAILED` |  | ✅ | ✅ |  |
| `RAF_SYSTEM_ENABLED_STATUS` | enabled | ✅ | ✅ |  |
| `RAF_SYSTEM_INFO_UPDATED` | systemInfo | ✅ | ✅ |  |

## Tables (enums and structures)

### RafAppearanceInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `appearanceID` | number |  |

### RafAppearanceSetInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `setID` | number |  |
| `setName` | string |  |
| `appearanceIDs` | number[] |  |

### RafIllusionInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `spellItemEnchantmentID` | number |  |

### RafInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `versions` | RafVersionInfo[] |  |
| `recruitmentInfo` | RafRecruitmentinfo? |  |
| `recruits` | RafRecruit[] |  |
| `claimInProgress` | bool |  |

### RafMonthCount (Structure)
| Field | Type | Notes |
|---|---|---|
| `lifetimeMonths` | number |  |
| `spentMonths` | number |  |
| `availableMonths` | number |  |

### RafMountInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `spellID` | number |  |
| `mountID` | number |  |

### RafPetInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `creatureID` | number |  |
| `speciesID` | number |  |
| `displayID` | number |  |
| `speciesName` | string |  |
| `description` | string |  |

### RafRecruit (Structure)
| Field | Type | Notes |
|---|---|---|
| `bnetAccountID` | number |  |
| `wowAccountGUID` | WOWGUID |  |
| `battleTag` | string |  |
| `monthsRemaining` | number |  |
| `subStatus` | RafRecruitSubStatus |  |
| `acceptanceID` | RecruitAcceptanceID |  |
| `versionRecruited` | RecruitAFriendRewardsVersion |  |
| `activities` | RafRecruitActivity[] |  |

### RafRecruitActivity (Structure)
| Field | Type | Notes |
|---|---|---|
| `activityID` | number |  |
| `rewardQuestID` | number |  |
| `state` | RafRecruitActivityState |  |

### RafRecruitActivityState (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Incomplete` | RafRecruitActivityState | = 0 |
| `Complete` | RafRecruitActivityState | = 1 |
| `RewardClaimed` | RafRecruitActivityState | = 2 |

### RafRecruitSubStatus (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Trial` | RafRecruitSubStatus | = 0 |
| `Active` | RafRecruitSubStatus | = 1 |
| `Inactive` | RafRecruitSubStatus | = 2 |

### RafRecruitmentinfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `recruitmentCode` | string |  |
| `recruitmentURL` | string |  |
| `expireTime` | number |  |
| `remainingTimeSeconds` | number |  |
| `totalUses` | number |  |
| `remainingUses` | number |  |
| `sourceRealm` | string |  |
| `sourceFaction` | string |  |

### RafReward (Structure)
| Field | Type | Notes |
|---|---|---|
| `rewardID` | number |  |
| `rafVersion` | RecruitAFriendRewardsVersion |  |
| `itemID` | number |  |
| `rewardType` | RafRewardType |  |
| `petInfo` | RafPetInfo? |  |
| `mountInfo` | RafMountInfo? |  |
| `appearanceInfo` | RafAppearanceInfo? |  |
| `titleInfo` | RafTitleInfo? |  |
| `appearanceSetInfo` | RafAppearanceSetInfo? |  |
| `illusionInfo` | RafIllusionInfo? |  |
| `canClaim` | bool |  |
| `claimed` | bool |  |
| `canAfford` | bool |  |
| `repeatable` | bool |  |
| `repeatableClaimCount` | number |  |
| `monthsRequired` | number |  |
| `monthCost` | number |  |
| `availableInMonths` | number |  |
| `iconID` | fileID |  |

### RafRewardType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Pet` | RafRewardType | = 0 |
| `Mount` | RafRewardType | = 1 |
| `Appearance` | RafRewardType | = 2 |
| `Title` | RafRewardType | = 3 |
| `GameTime` | RafRewardType | = 4 |
| `AppearanceSet` | RafRewardType | = 5 |
| `Illusion` | RafRewardType | = 6 |
| `Invalid` | RafRewardType | = 7 |

### RafSystemInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `maxRecruits` | number |  |
| `maxRecruitMonths` | number |  |
| `maxRecruitmentUses` | number |  |
| `daysInCycle` | number |  |

### RafTitleInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `titleMaskID` | number |  |

### RafVersionInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `rafVersion` | RecruitAFriendRewardsVersion |  |
| `monthCount` | RafMonthCount |  |
| `rewards` | RafReward[] |  |
| `nextReward` | RafReward? |  |
| `numAffordableRewards` | number |  |
| `numRecruits` | number |  |

