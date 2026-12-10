# CovenantSanctumUI (`C_CovenantSanctumUI`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_CovenantSanctumUI.CanAccessReservoir()` | canAccess | ✅ | ✅ |  |
| `C_CovenantSanctumUI.CanDepositAnima()` | canDeposit | ✅ | ✅ |  |
| `C_CovenantSanctumUI.DepositAnima()` |  | ✅ | ✅ |  |
| `C_CovenantSanctumUI.EndInteraction()` |  | ✅ | ✅ |  |
| `C_CovenantSanctumUI.GetAnimaInfo()` | currencyID, maxDisplayableValue | ✅ | ✅ |  |
| `C_CovenantSanctumUI.GetCurrentTalentTreeID()` | currentTalentTreeID | ✅ | ✅ |  |
| `C_CovenantSanctumUI.GetFeatures()` | features | ✅ | ✅ |  |
| `C_CovenantSanctumUI.GetRenownLevel()` | level | ✅ | ✅ |  |
| `C_CovenantSanctumUI.GetRenownLevels(covenantID)` | levels | ✅ | ✅ |  |
| `C_CovenantSanctumUI.GetRenownRewardsForLevel(covenantID, renownLevel)` | rewards | ✅ | ✅ |  |
| `C_CovenantSanctumUI.GetSanctumType()` | sanctumType | ✅ | ✅ |  |
| `C_CovenantSanctumUI.GetSoulCurrencies()` | currencyIDs | ✅ | ✅ |  |
| `C_CovenantSanctumUI.HasMaximumRenown()` | hasMaxRenown | ✅ | ✅ |  |
| `C_CovenantSanctumUI.IsPlayerInRenownCatchUpMode()` | isInCatchUpMode | ✅ | ✅ |  |
| `C_CovenantSanctumUI.IsWeeklyRenownCapped()` | isWeeklyCapped | ✅ | ✅ |  |
| `C_CovenantSanctumUI.RequestCatchUpState()` |  | ✅ | ✅ |  |

### Signatures

#### C_CovenantSanctumUI.CanAccessReservoir
```lua
C_CovenantSanctumUI.CanAccessReservoir() -> canAccess: bool
```

#### C_CovenantSanctumUI.CanDepositAnima
```lua
C_CovenantSanctumUI.CanDepositAnima() -> canDeposit: bool
```

#### C_CovenantSanctumUI.DepositAnima
```lua
C_CovenantSanctumUI.DepositAnima()
```

#### C_CovenantSanctumUI.EndInteraction
```lua
C_CovenantSanctumUI.EndInteraction()
```

#### C_CovenantSanctumUI.GetAnimaInfo
```lua
C_CovenantSanctumUI.GetAnimaInfo() -> currencyID: number, maxDisplayableValue: number
```

#### C_CovenantSanctumUI.GetCurrentTalentTreeID
```lua
C_CovenantSanctumUI.GetCurrentTalentTreeID() -> currentTalentTreeID: number?
```

#### C_CovenantSanctumUI.GetFeatures
```lua
C_CovenantSanctumUI.GetFeatures() -> features: CovenantSanctumFeatureInfo[]
```

#### C_CovenantSanctumUI.GetRenownLevel
```lua
C_CovenantSanctumUI.GetRenownLevel() -> level: number
```

#### C_CovenantSanctumUI.GetRenownLevels
```lua
C_CovenantSanctumUI.GetRenownLevels(covenantID: number) -> levels: CovenantSanctumRenownLevelInfo[]
```
Flags: secret args only when untainted

#### C_CovenantSanctumUI.GetRenownRewardsForLevel
```lua
C_CovenantSanctumUI.GetRenownRewardsForLevel(covenantID: number, renownLevel: number) -> rewards: CovenantSanctumRenownRewardInfo[]
```
Flags: secret args only when untainted

#### C_CovenantSanctumUI.GetSanctumType
```lua
C_CovenantSanctumUI.GetSanctumType() -> sanctumType: GarrTalentFeatureSubtype?
```

#### C_CovenantSanctumUI.GetSoulCurrencies
```lua
C_CovenantSanctumUI.GetSoulCurrencies() -> currencyIDs: number[]
```

#### C_CovenantSanctumUI.HasMaximumRenown
```lua
C_CovenantSanctumUI.HasMaximumRenown() -> hasMaxRenown: bool
```

#### C_CovenantSanctumUI.IsPlayerInRenownCatchUpMode
```lua
C_CovenantSanctumUI.IsPlayerInRenownCatchUpMode() -> isInCatchUpMode: bool
```

#### C_CovenantSanctumUI.IsWeeklyRenownCapped
```lua
C_CovenantSanctumUI.IsWeeklyRenownCapped() -> isWeeklyCapped: bool
```

#### C_CovenantSanctumUI.RequestCatchUpState
```lua
C_CovenantSanctumUI.RequestCatchUpState()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `COVENANT_RENOWN_CATCH_UP_STATE_UPDATE` |  | ✅ | ✅ |  |
| `COVENANT_SANCTUM_RENOWN_LEVEL_CHANGED` | newRenownLevel, oldRenownLevel | ✅ | ✅ |  |

## Tables (enums and structures)

### CovenantSanctumFeatureInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `garrTalentTreeID` | number |  |
| `featureType` | number |  |
| `uiOrder` | number |  |

### CovenantSanctumRenownLevelInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `level` | number |  |
| `locked` | bool |  |
| `isMilestone` | bool |  |
| `isCapstone` | bool |  |

### CovenantSanctumRenownRewardInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `uiOrder` | number |  |
| `itemID` | number? |  |
| `spellID` | number? |  |
| `mountID` | number? |  |
| `transmogID` | number? |  |
| `transmogSetID` | number? |  |
| `titleMaskID` | number? |  |
| `garrFollowerID` | number? |  |
| `transmogIllusionSourceID` | number? |  |
| `icon` | fileID? |  |
| `name` | cstring? |  |
| `description` | cstring? |  |
| `toastDescription` | cstring? |  |

