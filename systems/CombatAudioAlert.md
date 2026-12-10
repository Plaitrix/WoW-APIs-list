# CombatAudioAlert (`C_CombatAudioAlert`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_CombatAudioAlert.AddToKnownTargetingList(unit)` | added | ✅ | ✅ | restricted |
| `C_CombatAudioAlert.GetCategoryVoice(category)` | voice | ✅ | ✅ |  |
| `C_CombatAudioAlert.GetCategoryVolume(category)` | volume | ✅ | ✅ |  |
| `C_CombatAudioAlert.GetFormatSetting(unit, alertType)` | formatVal | ✅ | ✅ |  |
| `C_CombatAudioAlert.GetSpeakerSpeed()` | speed | ✅ | ✅ |  |
| `C_CombatAudioAlert.GetSpecSetting(setting)` | value | ✅ | ✅ |  |
| `C_CombatAudioAlert.GetThrottle(throttleType)` | throttle | ✅ | ✅ |  |
| `C_CombatAudioAlert.IsEnabled()` | isEnabled | ✅ | ✅ |  |
| `C_CombatAudioAlert.RemoveFromKnownTargetingList(unit)` | removed | ✅ | ✅ | restricted |
| `C_CombatAudioAlert.SetCategoryVoice(category, newVal)` | success | ✅ | ✅ |  |
| `C_CombatAudioAlert.SetCategoryVolume(category, newVal)` | success | ✅ | ✅ |  |
| `C_CombatAudioAlert.SetFormatSetting(unit, alertType, newVal)` | success | ✅ | ✅ |  |
| `C_CombatAudioAlert.SetSpeakerSpeed(newVal)` | success | ✅ | ✅ |  |
| `C_CombatAudioAlert.SetSpecSetting(setting, newVal)` | success | ✅ | ✅ |  |
| `C_CombatAudioAlert.SetThrottle(throttleType, newVal)` | success | ✅ | ✅ |  |
| `C_CombatAudioAlert.SpeakText(text, category, allowOverlap)` | utteranceID | ✅ | ✅ |  |

### Signatures

#### C_CombatAudioAlert.AddToKnownTargetingList
```lua
C_CombatAudioAlert.AddToKnownTargetingList(unit: UnitToken) -> added: bool
```
Flags: restricted, secret args only when untainted

#### C_CombatAudioAlert.GetCategoryVoice
```lua
C_CombatAudioAlert.GetCategoryVoice(category: CombatAudioAlertCategory) -> voice: number
```
Flags: secret args only when untainted

#### C_CombatAudioAlert.GetCategoryVolume
```lua
C_CombatAudioAlert.GetCategoryVolume(category: CombatAudioAlertCategory) -> volume: number
```
Flags: secret args only when untainted

#### C_CombatAudioAlert.GetFormatSetting
```lua
C_CombatAudioAlert.GetFormatSetting(unit: CombatAudioAlertUnit, alertType: CombatAudioAlertType) -> formatVal: number
```
Flags: secret args only when untainted

#### C_CombatAudioAlert.GetSpeakerSpeed
```lua
C_CombatAudioAlert.GetSpeakerSpeed() -> speed: number
```

#### C_CombatAudioAlert.GetSpecSetting
```lua
C_CombatAudioAlert.GetSpecSetting(setting: CombatAudioAlertSpecSetting) -> value: number
```
Flags: secret args only when untainted

#### C_CombatAudioAlert.GetThrottle
```lua
C_CombatAudioAlert.GetThrottle(throttleType: CombatAudioAlertThrottle) -> throttle: number
```
Flags: secret args only when untainted

#### C_CombatAudioAlert.IsEnabled
```lua
C_CombatAudioAlert.IsEnabled() -> isEnabled: bool
```

#### C_CombatAudioAlert.RemoveFromKnownTargetingList
```lua
C_CombatAudioAlert.RemoveFromKnownTargetingList(unit: UnitToken) -> removed: bool
```
Flags: restricted, secret args only when untainted

#### C_CombatAudioAlert.SetCategoryVoice
```lua
C_CombatAudioAlert.SetCategoryVoice(category: CombatAudioAlertCategory, newVal: number) -> success: bool
```
Flags: secret args only when untainted

#### C_CombatAudioAlert.SetCategoryVolume
```lua
C_CombatAudioAlert.SetCategoryVolume(category: CombatAudioAlertCategory, newVal: number) -> success: bool
```
Flags: secret args only when untainted

#### C_CombatAudioAlert.SetFormatSetting
```lua
C_CombatAudioAlert.SetFormatSetting(unit: CombatAudioAlertUnit, alertType: CombatAudioAlertType, newVal: number) -> success: bool
```
Flags: secret args only when untainted

#### C_CombatAudioAlert.SetSpeakerSpeed
```lua
C_CombatAudioAlert.SetSpeakerSpeed(newVal: number) -> success: bool
```
Flags: secret args only when untainted

#### C_CombatAudioAlert.SetSpecSetting
```lua
C_CombatAudioAlert.SetSpecSetting(setting: CombatAudioAlertSpecSetting, newVal: number) -> success: bool
```
Flags: secret args only when untainted

#### C_CombatAudioAlert.SetThrottle
```lua
C_CombatAudioAlert.SetThrottle(throttleType: CombatAudioAlertThrottle, newVal: number) -> success: bool
```
Flags: secret args only when untainted

#### C_CombatAudioAlert.SpeakText
```lua
C_CombatAudioAlert.SpeakText(text: string, category: CombatAudioAlertCategory, allowOverlap: bool) -> utteranceID: number
```
Flags: secret args only when untainted

