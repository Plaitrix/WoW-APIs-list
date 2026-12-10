# PlayerInfo (`C_PlayerInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_PlayerInfo.CanPlayerEnterChromieTime()` | canEnter | ✅ | ✅ |  |
| `C_PlayerInfo.CanPlayerUseAreaLoot()` | canUseAreaLoot | ✅ | ✅ |  |
| `C_PlayerInfo.CanPlayerUseMountEquipment()` | canUseMountEquipment, failureReason | ✅ | ✅ |  |
| `C_PlayerInfo.CanUseItem(itemID)` | isUseable | ✅ | ✅ |  |
| `C_PlayerInfo.GetAlternateFormInfo()` | hasAlternateForm, inAlternateForm | ✅ | ✅ |  |
| `C_PlayerInfo.GetContentDifficultyCreatureForPlayer(unitToken)` | difficulty | ✅ | ✅ |  |
| `C_PlayerInfo.GetContentDifficultyQuestForPlayer(questID)` | difficulty | ✅ | ✅ |  |
| `C_PlayerInfo.GetDisplayID()` | displayID | ✅ | ✅ |  |
| `C_PlayerInfo.GetGlidingInfo()` | isGliding, canGlide, forwardSpeed | ✅ | ✅ |  |
| `C_PlayerInfo.GetInstancesUnlockedAtLevel(level, isRaid)` | dungeonID | ✅ | ✅ |  |
| `C_PlayerInfo.GetNativeDisplayID()` | nativeDisplayID | ✅ | ✅ |  |
| `C_PlayerInfo.GetPetStableCreatureDisplayInfoID(index)` | creatureDisplayInfoID | ✅ | ✅ |  |
| `C_PlayerInfo.GetPlayerCharacterData()` | characterData | ✅ | ✅ |  |
| `C_PlayerInfo.GetPlayerMythicPlusRatingSummary(playerToken)` | ratingSummary | ✅ | ✅ |  |
| `C_PlayerInfo.HasAccountInventoryLock()` | hasAccountInventoryLock | ✅ | ✅ |  |
| `C_PlayerInfo.HasVisibleInvSlot(slot)` | isVisible | ✅ | ✅ |  |
| `C_PlayerInfo.IsAccountBankEnabled()` | isAccountBankEnabled | ✅ | ✅ |  |
| `C_PlayerInfo.IsCharacterBankEnabled()` | isCharacterBankEnabled | ✅ | ✅ |  |
| `C_PlayerInfo.IsDisplayRaceNative()` | isDisplayRaceNative | ✅ | ✅ |  |
| `C_PlayerInfo.IsExpansionLandingPageUnlockedForPlayer(expansionID)` | isUnlocked | ✅ | ✅ |  |
| `C_PlayerInfo.IsMirrorImage()` | isMirrorImage | ✅ | ✅ |  |
| `C_PlayerInfo.IsPlayerEligibleForNPE()` | isEligible, failureReason | ✅ | ✅ |  |
| `C_PlayerInfo.IsPlayerEligibleForNPEv2()` | isEligible, failureReason | ✅ | ✅ |  |
| `C_PlayerInfo.IsPlayerInChromieTime()` | inChromieTime | ✅ | ✅ |  |
| `C_PlayerInfo.IsPlayerInRPE()` | isInRPE | ✅ | ✅ |  |
| `C_PlayerInfo.IsPlayerInTimerunningHeroicWorldTier()` | inTimerunningHeroicWorldTier | ✅ | ✅ |  |
| `C_PlayerInfo.IsPlayerNPERestricted()` | isRestricted | ✅ | ✅ |  |
| `C_PlayerInfo.IsReturningCharacter()` | isReturning | ✅ | ✅ |  |
| `C_PlayerInfo.IsSelfFoundActive()` | active | ✅ | ✅ |  |
| `C_PlayerInfo.IsTradingPostAvailable()` | isAvailable | ✅ | ✅ |  |
| `C_PlayerInfo.IsTravelersLogAvailable()` | isAvailable | ✅ | ✅ |  |
| `C_PlayerInfo.IsTutorialsTabAvailable()` | isAvailable | ✅ | ✅ |  |
| `C_PlayerInfo.ShouldDisplaySurname()` | display | ✅ | ✅ |  |

### Signatures

#### C_PlayerInfo.CanPlayerEnterChromieTime
```lua
C_PlayerInfo.CanPlayerEnterChromieTime() -> canEnter: bool
```

#### C_PlayerInfo.CanPlayerUseAreaLoot
```lua
C_PlayerInfo.CanPlayerUseAreaLoot() -> canUseAreaLoot: bool
```

#### C_PlayerInfo.CanPlayerUseMountEquipment
```lua
C_PlayerInfo.CanPlayerUseMountEquipment() -> canUseMountEquipment: bool, failureReason: string
```

#### C_PlayerInfo.CanUseItem
```lua
C_PlayerInfo.CanUseItem(itemID: number) -> isUseable: bool
```
Flags: secret args only when untainted

#### C_PlayerInfo.GetAlternateFormInfo
```lua
C_PlayerInfo.GetAlternateFormInfo() -> hasAlternateForm: bool, inAlternateForm: bool
```

#### C_PlayerInfo.GetContentDifficultyCreatureForPlayer
```lua
C_PlayerInfo.GetContentDifficultyCreatureForPlayer(unitToken: UnitToken) -> difficulty: RelativeContentDifficulty
```
Flags: secret args only when untainted

#### C_PlayerInfo.GetContentDifficultyQuestForPlayer
```lua
C_PlayerInfo.GetContentDifficultyQuestForPlayer(questID: number) -> difficulty: RelativeContentDifficulty
```
Flags: secret args only when untainted

#### C_PlayerInfo.GetDisplayID
```lua
C_PlayerInfo.GetDisplayID() -> displayID: number
```

#### C_PlayerInfo.GetGlidingInfo
```lua
C_PlayerInfo.GetGlidingInfo() -> isGliding: bool, canGlide: bool, forwardSpeed: number
```

#### C_PlayerInfo.GetInstancesUnlockedAtLevel
```lua
C_PlayerInfo.GetInstancesUnlockedAtLevel(level: number, isRaid: bool) -> dungeonID: number[]
```
Flags: secret args only when untainted

#### C_PlayerInfo.GetNativeDisplayID
```lua
C_PlayerInfo.GetNativeDisplayID() -> nativeDisplayID: number
```

#### C_PlayerInfo.GetPetStableCreatureDisplayInfoID
```lua
C_PlayerInfo.GetPetStableCreatureDisplayInfoID(index: number) -> creatureDisplayInfoID: number
```
Flags: secret args only when untainted

#### C_PlayerInfo.GetPlayerCharacterData
```lua
C_PlayerInfo.GetPlayerCharacterData() -> characterData: PlayerInfoCharacterData
```

#### C_PlayerInfo.GetPlayerMythicPlusRatingSummary
> Returns the players mythic+ rating summary which includes the runs they've completed as well as their current season m+ rating
```lua
C_PlayerInfo.GetPlayerMythicPlusRatingSummary(playerToken: UnitToken) -> ratingSummary: MythicPlusRatingSummary
```
Flags: secret args only when untainted

#### C_PlayerInfo.HasAccountInventoryLock
```lua
C_PlayerInfo.HasAccountInventoryLock() -> hasAccountInventoryLock: bool
```

#### C_PlayerInfo.HasVisibleInvSlot
```lua
C_PlayerInfo.HasVisibleInvSlot(slot: luaIndex) -> isVisible: bool
```
Flags: secret args only when untainted

#### C_PlayerInfo.IsAccountBankEnabled
```lua
C_PlayerInfo.IsAccountBankEnabled() -> isAccountBankEnabled: bool
```

#### C_PlayerInfo.IsCharacterBankEnabled
```lua
C_PlayerInfo.IsCharacterBankEnabled() -> isCharacterBankEnabled: bool
```

#### C_PlayerInfo.IsDisplayRaceNative
```lua
C_PlayerInfo.IsDisplayRaceNative() -> isDisplayRaceNative: bool
```

#### C_PlayerInfo.IsExpansionLandingPageUnlockedForPlayer
```lua
C_PlayerInfo.IsExpansionLandingPageUnlockedForPlayer(expansionID: number) -> isUnlocked: bool
```
Flags: secret args only when untainted

#### C_PlayerInfo.IsMirrorImage
```lua
C_PlayerInfo.IsMirrorImage() -> isMirrorImage: bool
```

#### C_PlayerInfo.IsPlayerEligibleForNPE
```lua
C_PlayerInfo.IsPlayerEligibleForNPE() -> isEligible: bool, failureReason: string
```

#### C_PlayerInfo.IsPlayerEligibleForNPEv2
```lua
C_PlayerInfo.IsPlayerEligibleForNPEv2() -> isEligible: bool, failureReason: string
```

#### C_PlayerInfo.IsPlayerInChromieTime
```lua
C_PlayerInfo.IsPlayerInChromieTime() -> inChromieTime: bool
```

#### C_PlayerInfo.IsPlayerInRPE
```lua
C_PlayerInfo.IsPlayerInRPE() -> isInRPE: bool
```

#### C_PlayerInfo.IsPlayerInTimerunningHeroicWorldTier
```lua
C_PlayerInfo.IsPlayerInTimerunningHeroicWorldTier() -> inTimerunningHeroicWorldTier: bool
```

#### C_PlayerInfo.IsPlayerNPERestricted
```lua
C_PlayerInfo.IsPlayerNPERestricted() -> isRestricted: bool
```

#### C_PlayerInfo.IsReturningCharacter
```lua
C_PlayerInfo.IsReturningCharacter() -> isReturning: bool
```

#### C_PlayerInfo.IsSelfFoundActive
```lua
C_PlayerInfo.IsSelfFoundActive() -> active: bool
```

#### C_PlayerInfo.IsTradingPostAvailable
```lua
C_PlayerInfo.IsTradingPostAvailable() -> isAvailable: bool
```

#### C_PlayerInfo.IsTravelersLogAvailable
```lua
C_PlayerInfo.IsTravelersLogAvailable() -> isAvailable: bool
```

#### C_PlayerInfo.IsTutorialsTabAvailable
```lua
C_PlayerInfo.IsTutorialsTabAvailable() -> isAvailable: bool
```

#### C_PlayerInfo.ShouldDisplaySurname
```lua
C_PlayerInfo.ShouldDisplaySurname() -> display: bool
```

## Tables (enums and structures)

### MythicPlusRatingMapSummary (Structure)
| Field | Type | Notes |
|---|---|---|
| `challengeModeID` | number |  |
| `mapScore` | number |  |
| `bestRunLevel` | number |  |
| `bestRunDurationMS` | number |  |
| `finishedSuccess` | bool |  |

### MythicPlusRatingSummary (Structure)
| Field | Type | Notes |
|---|---|---|
| `currentSeasonScore` | number |  |
| `runs` | MythicPlusRatingMapSummary[] |  |

