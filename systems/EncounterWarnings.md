# EncounterWarnings (`C_EncounterWarnings`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_EncounterWarnings.GetColorForSeverity(severity)` | color | ✅ | ✅ |  |
| `C_EncounterWarnings.GetEditModeWarningInfo(severity)` | warningInfo | ✅ | ✅ |  |
| `C_EncounterWarnings.GetPlayCustomSoundsWhenHidden()` | play | ✅ | ✅ |  |
| `C_EncounterWarnings.GetSoundKitForSeverity(severity)` | soundKitID | ✅ | ✅ |  |
| `C_EncounterWarnings.GetWarningsShown()` | shown | ✅ | ✅ |  |
| `C_EncounterWarnings.IsFeatureAvailable()` | isAvailable | ✅ | ✅ |  |
| `C_EncounterWarnings.IsFeatureEnabled()` | isAvailableAndEnabled | ✅ | ✅ |  |
| `C_EncounterWarnings.PlaySound(severity)` | soundHandle | ✅ | ✅ |  |
| `C_EncounterWarnings.SetPlayCustomSoundsWhenHidden(play)` |  | ✅ | ✅ | no secret args |
| `C_EncounterWarnings.SetWarningsShown(shown)` |  | ✅ | ✅ | no secret args |

### Signatures

#### C_EncounterWarnings.GetColorForSeverity
```lua
C_EncounterWarnings.GetColorForSeverity(severity: EncounterEventSeverity) -> color: ColorMixin
```
Flags: secret args only when untainted

#### C_EncounterWarnings.GetEditModeWarningInfo
```lua
C_EncounterWarnings.GetEditModeWarningInfo(severity: EncounterEventSeverity) -> warningInfo: EncounterWarningInfo
```
Flags: secret args only when untainted

#### C_EncounterWarnings.GetPlayCustomSoundsWhenHidden
> Returns true if custom sound alerts are allowed to play for hidden warning messages.
```lua
C_EncounterWarnings.GetPlayCustomSoundsWhenHidden() -> play: bool
```

#### C_EncounterWarnings.GetSoundKitForSeverity
```lua
C_EncounterWarnings.GetSoundKitForSeverity(severity: EncounterEventSeverity) -> soundKitID: number
```
Flags: secret args only when untainted

#### C_EncounterWarnings.GetWarningsShown
> Returns true if text messages for encounter events are allowed to be shown.
```lua
C_EncounterWarnings.GetWarningsShown() -> shown: bool
```

#### C_EncounterWarnings.IsFeatureAvailable
```lua
C_EncounterWarnings.IsFeatureAvailable() -> isAvailable: bool
```

#### C_EncounterWarnings.IsFeatureEnabled
```lua
C_EncounterWarnings.IsFeatureEnabled() -> isAvailableAndEnabled: bool
```

#### C_EncounterWarnings.PlaySound
```lua
C_EncounterWarnings.PlaySound(severity: EncounterEventSeverity) -> soundHandle: number
```
Flags: secret args only when untainted

#### C_EncounterWarnings.SetPlayCustomSoundsWhenHidden
> Controls whether custom sound alerts for encounter events are allowed to play for warning messages that are hidden.
```lua
C_EncounterWarnings.SetPlayCustomSoundsWhenHidden(play: bool)
```
Flags: no secret args

#### C_EncounterWarnings.SetWarningsShown
> Controls whether text messages for encounter events are allowed to be shown.
```lua
C_EncounterWarnings.SetWarningsShown(shown: bool)
```
Flags: no secret args

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ENCOUNTER_WARNING` | encounterWarningInfo | ✅ | ✅ |  |

## Tables (enums and structures)

### EncounterWarningInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `text` | cstring |  |
| `casterGUID` | WOWGUID |  |
| `casterName` | cstring |  |
| `targetGUID` | WOWGUID |  |
| `targetName` | cstring |  |
| `iconFileID` | number |  |
| `tooltipSpellID` | number |  |
| `isDeadly` | bool |  |
| `color` | ColorMixin |  |
| `duration` | Seconds |  |
| `severity` | EncounterEventSeverity |  |
| `shouldPlaySound` | bool |  |
| `shouldShowChatMessage` | bool |  |
| `shouldShowWarning` | bool |  |

