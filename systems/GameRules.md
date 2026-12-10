# GameRules (`C_GameRules`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_GameRules.AccountHasSDEnabled()` | isSDEnabled | ✅ | ✅ |  |
| `C_GameRules.AlreadyShownOnce()` | alreadyShownOnce | ✅ | ❌ |  |
| `C_GameRules.AutoConnectToGameModeRealm(gameModeRecordID)` |  | ✅ | ✅ |  |
| `C_GameRules.DoesGameModeHavePromo(gameModeRecordID)` | hasPromo | ✅ | ✅ |  |
| `C_GameRules.GetActiveGameMode()` | gameMode | ✅ | ✅ |  |
| `C_GameRules.GetActiveGameModeForSplashScreen()` | activeGameModeForSplashScreen | ✅ | ❌ |  |
| `C_GameRules.GetActiveGameModeRecIdForSplashScreen()` | activeGameModeRecIdForSplashScreen | ✅ | ❌ |  |
| `C_GameRules.GetCurrentEventRealmQueues()` | eventRealmQueues | ✅ | ✅ |  |
| `C_GameRules.GetCurrentGameModeDisplayInfo()` | info | ✅ | ✅ |  |
| `C_GameRules.GetCurrentGameModeRecordID()` | gameModeRecordID | ✅ | ✅ |  |
| `C_GameRules.GetDisplayedGameModeRecordIDAtIndex(displayIndex)` | gameModeRecordID | ✅ | ✅ |  |
| `C_GameRules.GetForeverExperiencePreset()` | preset | ✅ | ✅ |  |
| `C_GameRules.GetGameModeDisplayInfoByRecordID(gameModeRecordID)` | info | ✅ | ✅ |  |
| `C_GameRules.GetGameModeGlueScreenName()` | screenName | ✅ | ✅ |  |
| `C_GameRules.GetGameModePromoGlobalString(gameModeRecordID)` | promoGlobalString | ✅ | ✅ |  |
| `C_GameRules.GetGameRuleAsFloat(gameRule, decimalPlaces)` | value | ✅ | ✅ |  |
| `C_GameRules.GetGameRuleAsFrameStrata(gameRule)` | frameStrata | ✅ | ✅ |  |
| `C_GameRules.GetNumDisplayedGameModes()` | numDisplayedGameModes | ✅ | ✅ |  |
| `C_GameRules.IsAccountKeyBindingsEnabled()` | active | ✅ | ❌ |  |
| `C_GameRules.IsCharacterlessLoginActive()` | active | ✅ | ✅ |  |
| `C_GameRules.IsClassAllowedForGameMode(classID)` | valid | ✅ | ✅ |  |
| `C_GameRules.IsGameModeEnabled(gameModeRecordID)` | enabled | ✅ | ✅ |  |
| `C_GameRules.IsGameRuleActive(gameRule)` | isActive | ✅ | ✅ |  |
| `C_GameRules.IsHardcoreActive()` | active | ✅ | ✅ |  |
| `C_GameRules.IsMultiActionBarVisibilityForced()` | valid | ✅ | ✅ |  |
| `C_GameRules.IsPersonalResourceDisplayEnabled()` | isPersonalResourceDisplayEnabled | ✅ | ✅ |  |
| `C_GameRules.IsPlunderstorm()` | active | ✅ | ✅ |  |
| `C_GameRules.IsRewardsShopEnabled()` | enabled | ✅ | ❌ |  |
| `C_GameRules.IsSDHDToggleEnabled()` | isEnabled | ✅ | ✅ |  |
| `C_GameRules.IsSelfFoundAllowed()` | active | ✅ | ✅ |  |
| `C_GameRules.IsStandard()` | active | ✅ | ✅ |  |
| `C_GameRules.IsWoWHack()` | active | ✅ | ✅ |  |
| `C_GameRules.SetAlreadyShownOnce(alreadyShownOnce)` |  | ✅ | ❌ |  |
| `C_GameRules.SetForeverExperiencePresetPostLogin(preset)` |  | ✅ | ✅ |  |
| `C_GameRules.SetForeverExperiencePresetPreLogin(preset)` |  | ✅ | ✅ |  |
| `C_GameRules.SetSDHDToggleValue(setToSD, usageLocation)` |  | ✅ | ✅ |  |
| `C_GameRules.ShouldShowGameModeSplashScreen()` | shouldShowGameModeSplashScreen | ✅ | ❌ |  |

### Signatures

#### C_GameRules.AccountHasSDEnabled
```lua
C_GameRules.AccountHasSDEnabled() -> isSDEnabled: bool
```

#### C_GameRules.AlreadyShownOnce
```lua
C_GameRules.AlreadyShownOnce() -> alreadyShownOnce: bool
```
Not in Forever.

#### C_GameRules.AutoConnectToGameModeRealm
```lua
C_GameRules.AutoConnectToGameModeRealm(gameModeRecordID: number)
```
Flags: secret args only when untainted

#### C_GameRules.DoesGameModeHavePromo
```lua
C_GameRules.DoesGameModeHavePromo(gameModeRecordID: number) -> hasPromo: bool
```
Flags: secret args only when untainted

#### C_GameRules.GetActiveGameMode
```lua
C_GameRules.GetActiveGameMode() -> gameMode: GameMode
```

#### C_GameRules.GetActiveGameModeForSplashScreen
```lua
C_GameRules.GetActiveGameModeForSplashScreen() -> activeGameModeForSplashScreen: GameMode?
```
Not in Forever.

#### C_GameRules.GetActiveGameModeRecIdForSplashScreen
```lua
C_GameRules.GetActiveGameModeRecIdForSplashScreen() -> activeGameModeRecIdForSplashScreen: number?
```
Not in Forever.

#### C_GameRules.GetCurrentEventRealmQueues
```lua
C_GameRules.GetCurrentEventRealmQueues() -> eventRealmQueues: EventRealmQueues
```

#### C_GameRules.GetCurrentGameModeDisplayInfo
```lua
C_GameRules.GetCurrentGameModeDisplayInfo() -> info: GameModeDisplayInfo?
```

#### C_GameRules.GetCurrentGameModeRecordID
```lua
C_GameRules.GetCurrentGameModeRecordID() -> gameModeRecordID: number
```

#### C_GameRules.GetDisplayedGameModeRecordIDAtIndex
```lua
C_GameRules.GetDisplayedGameModeRecordIDAtIndex(displayIndex: luaIndex) -> gameModeRecordID: number
```
Flags: secret args only when untainted

#### C_GameRules.GetForeverExperiencePreset
```lua
C_GameRules.GetForeverExperiencePreset() -> preset: ForeverExperiencePreset?
```

#### C_GameRules.GetGameModeDisplayInfoByRecordID
```lua
C_GameRules.GetGameModeDisplayInfoByRecordID(gameModeRecordID: number) -> info: GameModeDisplayInfo?
```
Flags: secret args only when untainted

#### C_GameRules.GetGameModeGlueScreenName
```lua
C_GameRules.GetGameModeGlueScreenName() -> screenName: cstring
```

#### C_GameRules.GetGameModePromoGlobalString
```lua
C_GameRules.GetGameModePromoGlobalString(gameModeRecordID: number) -> promoGlobalString: cstring
```
Flags: secret args only when untainted

#### C_GameRules.GetGameRuleAsFloat
> Returns the numeric value specified in the Game Rule, multiplied by 0.1 for every decimal place requested
```lua
C_GameRules.GetGameRuleAsFloat(gameRule: GameRule, decimalPlaces: number) -> value: number
```
Flags: secret args only when untainted

#### C_GameRules.GetGameRuleAsFrameStrata
> Returns the value specified in the Game Rule converted to a frame strata
```lua
C_GameRules.GetGameRuleAsFrameStrata(gameRule: GameRule) -> frameStrata: cstring
```
Flags: secret args only when untainted

#### C_GameRules.GetNumDisplayedGameModes
```lua
C_GameRules.GetNumDisplayedGameModes() -> numDisplayedGameModes: number
```

#### C_GameRules.IsAccountKeyBindingsEnabled
```lua
C_GameRules.IsAccountKeyBindingsEnabled() -> active: bool
```
Not in Forever.

#### C_GameRules.IsCharacterlessLoginActive
```lua
C_GameRules.IsCharacterlessLoginActive() -> active: bool
```

#### C_GameRules.IsClassAllowedForGameMode
```lua
C_GameRules.IsClassAllowedForGameMode(classID: number) -> valid: bool
```
Flags: secret args only when untainted

#### C_GameRules.IsGameModeEnabled
```lua
C_GameRules.IsGameModeEnabled(gameModeRecordID: number) -> enabled: bool
```
Flags: secret args only when untainted

#### C_GameRules.IsGameRuleActive
```lua
C_GameRules.IsGameRuleActive(gameRule: GameRule) -> isActive: bool
```
Flags: secret args only when untainted

#### C_GameRules.IsHardcoreActive
```lua
C_GameRules.IsHardcoreActive() -> active: bool
```

#### C_GameRules.IsMultiActionBarVisibilityForced
```lua
C_GameRules.IsMultiActionBarVisibilityForced() -> valid: bool
```

#### C_GameRules.IsPersonalResourceDisplayEnabled
> Checks the game rule as well as nameplateShowSelf
```lua
C_GameRules.IsPersonalResourceDisplayEnabled() -> isPersonalResourceDisplayEnabled: bool
```

#### C_GameRules.IsPlunderstorm
```lua
C_GameRules.IsPlunderstorm() -> active: bool
```

#### C_GameRules.IsRewardsShopEnabled
```lua
C_GameRules.IsRewardsShopEnabled() -> enabled: bool
```
Not in Forever.

#### C_GameRules.IsSDHDToggleEnabled
```lua
C_GameRules.IsSDHDToggleEnabled() -> isEnabled: bool
```

#### C_GameRules.IsSelfFoundAllowed
```lua
C_GameRules.IsSelfFoundAllowed() -> active: bool
```

#### C_GameRules.IsStandard
```lua
C_GameRules.IsStandard() -> active: bool
```

#### C_GameRules.IsWoWHack
```lua
C_GameRules.IsWoWHack() -> active: bool
```

#### C_GameRules.SetAlreadyShownOnce
```lua
C_GameRules.SetAlreadyShownOnce(alreadyShownOnce: bool)
```
Not in Forever.
Flags: secret args only when untainted

#### C_GameRules.SetForeverExperiencePresetPostLogin
```lua
C_GameRules.SetForeverExperiencePresetPostLogin(preset: ForeverExperiencePreset)
```
Flags: secret args only when untainted

#### C_GameRules.SetForeverExperiencePresetPreLogin
```lua
C_GameRules.SetForeverExperiencePresetPreLogin(preset: ForeverExperiencePreset)
```
Flags: secret args only when untainted

#### C_GameRules.SetSDHDToggleValue
```lua
C_GameRules.SetSDHDToggleValue(setToSD: bool, usageLocation: SdToggleUsageLocationUI)
```
Flags: secret args only when untainted

#### C_GameRules.ShouldShowGameModeSplashScreen
```lua
C_GameRules.ShouldShowGameModeSplashScreen() -> shouldShowGameModeSplashScreen: bool
```
Not in Forever.

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ACTIVE_GAME_MODE_UPDATED` | gameMode | ✅ | ✅ |  |
| `AVAILABLE_GAME_MODES_UPDATED` |  | ✅ | ✅ |  |
| `EVENT_REALM_QUEUES_UPDATED` | eventRealmQueues | ✅ | ✅ |  |
| `GAME_MODE_DISPLAY_INFO_UPDATED` |  | ✅ | ✅ |  |
| `GAME_MODE_DISPLAY_MODE_TOGGLE_DISABLED` | gameModeRecordID, disabled | ✅ | ✅ |  |
| `GAME_RULES_CHANGED` |  | ✅ | ✅ |  |
| `SETTINGS_HEADER_TEXT_UPDATE` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### ForeverExperiencePreset (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Classic` | ForeverExperiencePreset | = 0 |
| `Enhanced` | ForeverExperiencePreset | = 1 |

### GameModeDisplayInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `logo` | fileID |  |
| `logoHeight` | number |  |
| `logoVerticalOffset` | number |  |
| `logoShrunkenHeight` | number |  |
| `logoUsesDarkBackdrop` | bool |  |
| `characterCreateExtraHeight` | number |  |
| `characterCreateOuterBorder` | fileID |  |

### SdToggleUsageLocationUI (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `BeforeLogin` | SdToggleUsageLocationUI | = 0 |
| `CharacterCreation` | SdToggleUsageLocationUI | = 1 |
| `BarberShop` | SdToggleUsageLocationUI | = 2 |
| `OptionsMenu` | SdToggleUsageLocationUI | = 3 |

