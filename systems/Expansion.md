# Expansion (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `CanUpgradeToCurrentExpansion()` | canUpgradeExpansion | ✅ | ✅ |  |
| `DoesCurrentLocaleSellExpansionLevels()` | regionSellsExpansions | ✅ | ✅ |  |
| `GetAccountExpansionLevel()` | expansionLevel | ✅ | ✅ |  |
| `GetClientDisplayExpansionLevel()` | expansionLevel | ✅ | ✅ |  |
| `GetCreditsDisplayInfo()` | info | ✅ | ✅ |  |
| `GetCurrentRegionName()` | regionName | ✅ | ✅ |  |
| `GetExpansionDisplayInfo(expansionLevel, [desiredReleaseType])` | info | ✅ | ✅ |  |
| `GetExpansionForLevel(playerLevel)` | expansionLevel | ✅ | ✅ |  |
| `GetExpansionLevel()` | expansionLevel | ✅ | ✅ |  |
| `GetExpansionTrialInfo()` | isExpansionTrialAccount, expansionTrialRemainingSeconds | ✅ | ✅ |  |
| `GetMaxLevelForExpansionLevel(expansionLevel)` | maxLevel | ✅ | ✅ |  |
| `GetMaxLevelForLatestExpansion()` | maxLevel | ✅ | ✅ |  |
| `GetMaxLevelForPlayerExpansion()` | maxLevel | ✅ | ✅ |  |
| `GetMaximumExpansionLevel()` | expansionLevel | ✅ | ✅ |  |
| `GetMinimumExpansionLevel()` | expansionLevel | ✅ | ✅ |  |
| `GetNumExpansions()` | numExpansions | ✅ | ✅ |  |
| `GetServerExpansionLevel()` | serverExpansionLevel | ✅ | ✅ |  |
| `GetUpgradeExpansionLevel()` | upgradeExpansionLevel | ✅ | ✅ |  |
| `IsDemonHunterAvailable()` | available | ✅ | ✅ |  |
| `IsExpansionTrial()` | isExpansionTrialAccount | ✅ | ✅ |  |
| `IsTrialAccount()` | isTrialAccount | ✅ | ✅ |  |
| `IsVeteranTrialAccount()` | isVeteranTrialAccount | ✅ | ✅ |  |
| `SendSubscriptionInterstitialResponse(response)` |  | ✅ | ✅ | restricted |
| `ShouldShowExpansionUpgradeBanner()` | showUpgradeBanner | ✅ | ✅ |  |

### Signatures

#### CanUpgradeToCurrentExpansion
```lua
CanUpgradeToCurrentExpansion() -> canUpgradeExpansion: bool
```

#### DoesCurrentLocaleSellExpansionLevels
```lua
DoesCurrentLocaleSellExpansionLevels() -> regionSellsExpansions: bool
```

#### GetAccountExpansionLevel
```lua
GetAccountExpansionLevel() -> expansionLevel: number
```

#### GetClientDisplayExpansionLevel
```lua
GetClientDisplayExpansionLevel() -> expansionLevel: number
```

#### GetCreditsDisplayInfo
```lua
GetCreditsDisplayInfo() -> info: CreditsDisplayInfo[]
```

#### GetCurrentRegionName
```lua
GetCurrentRegionName() -> regionName: cstring
```

#### GetExpansionDisplayInfo
```lua
GetExpansionDisplayInfo(expansionLevel: number, desiredReleaseType: ReleaseType?) -> info: ExpansionDisplayInfo?
```
Flags: secret args only when untainted

#### GetExpansionForLevel
```lua
GetExpansionForLevel(playerLevel: number) -> expansionLevel: number
```
Flags: secret args only when untainted

#### GetExpansionLevel
```lua
GetExpansionLevel() -> expansionLevel: number
```

#### GetExpansionTrialInfo
```lua
GetExpansionTrialInfo() -> isExpansionTrialAccount: bool, expansionTrialRemainingSeconds: time_t?
```

#### GetMaxLevelForExpansionLevel
> Maps an expansion level to a maximum character level for that expansion.
```lua
GetMaxLevelForExpansionLevel(expansionLevel: number) -> maxLevel: number
```
Flags: secret args only when untainted

#### GetMaxLevelForLatestExpansion
```lua
GetMaxLevelForLatestExpansion() -> maxLevel: number
```

#### GetMaxLevelForPlayerExpansion
```lua
GetMaxLevelForPlayerExpansion() -> maxLevel: number
```

#### GetMaximumExpansionLevel
```lua
GetMaximumExpansionLevel() -> expansionLevel: number
```

#### GetMinimumExpansionLevel
```lua
GetMinimumExpansionLevel() -> expansionLevel: number
```

#### GetNumExpansions
```lua
GetNumExpansions() -> numExpansions: number
```

#### GetServerExpansionLevel
```lua
GetServerExpansionLevel() -> serverExpansionLevel: number
```

#### GetUpgradeExpansionLevel
```lua
GetUpgradeExpansionLevel() -> upgradeExpansionLevel: number
```

#### IsDemonHunterAvailable
```lua
IsDemonHunterAvailable() -> available: bool
```

#### IsExpansionTrial
```lua
IsExpansionTrial() -> isExpansionTrialAccount: bool
```

#### IsTrialAccount
```lua
IsTrialAccount() -> isTrialAccount: bool
```

#### IsVeteranTrialAccount
```lua
IsVeteranTrialAccount() -> isVeteranTrialAccount: bool
```

#### SendSubscriptionInterstitialResponse
```lua
SendSubscriptionInterstitialResponse(response: SubscriptionInterstitialResponseType)
```
Flags: restricted, secret args only when untainted

#### ShouldShowExpansionUpgradeBanner
```lua
ShouldShowExpansionUpgradeBanner() -> showUpgradeBanner: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `MAX_EXPANSION_LEVEL_UPDATED` |  | ✅ | ✅ |  |
| `MIN_EXPANSION_LEVEL_UPDATED` |  | ✅ | ✅ |  |
| `SHOW_SUBSCRIPTION_INTERSTITIAL` | type | ✅ | ✅ |  |

## Tables (enums and structures)

### CreditsDisplayInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `isDefault` | bool |  |
| `creditsFileID` | number |  |
| `keyArt` | string |  |
| `background` | string |  |
| `name` | string |  |
| `logo` | fileID |  |
| `soundKit` | number? |  |

### ExpansionDisplayInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `logo` | fileID |  |
| `banner` | textureAtlas |  |
| `features` | ExpansionDisplayInfoFeature[] |  |
| `highResBackgroundID` | fileID |  |
| `lowResBackgroundID` | fileID |  |
| `textureKit` | textureKit |  |
| `glueAmbianceSoundKit` | number? |  |
| `glueMusicSoundKit` | number? |  |
| `glueCreditsSoundKit` | number? |  |

### ExpansionDisplayInfoFeature (Structure)
| Field | Type | Notes |
|---|---|---|
| `icon` | fileID |  |
| `text` | cstring |  |

### SubscriptionInterstitialResponseType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Clicked` | SubscriptionInterstitialResponseType | = 0 |
| `Closed` | SubscriptionInterstitialResponseType | = 1 |
| `WebRedirect` | SubscriptionInterstitialResponseType | = 2 |

### SubscriptionInterstitialType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Standard` | SubscriptionInterstitialType | = 0 |
| `LeftNpeArea` | SubscriptionInterstitialType | = 1 |
| `MaxLevel` | SubscriptionInterstitialType | = 2 |
| `SubscriptionPeriod` | SubscriptionInterstitialType | = 3 |

