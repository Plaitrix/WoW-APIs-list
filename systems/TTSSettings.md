# TTSSettings (`C_TTSSettings`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_TTSSettings.GetChannelEnabled(channelInfo)` | enabled | ✅ | ✅ |  |
| `C_TTSSettings.GetCharacterSettingsSaved()` | settingsBeenSaved | ✅ | ✅ |  |
| `C_TTSSettings.GetChatTypeEnabled(chatName)` | enabled | ✅ | ✅ |  |
| `C_TTSSettings.GetSetting(setting)` | enabled | ✅ | ✅ |  |
| `C_TTSSettings.GetSpeechRate()` | rate | ✅ | ✅ |  |
| `C_TTSSettings.GetSpeechVolume()` | volume | ✅ | ✅ |  |
| `C_TTSSettings.GetVoiceOptionID(voiceType)` | voiceID | ✅ | ✅ |  |
| `C_TTSSettings.GetVoiceOptionName(voiceType)` | voiceName | ✅ | ✅ |  |
| `C_TTSSettings.MarkCharacterSettingsSaved()` |  | ✅ | ✅ |  |
| `C_TTSSettings.SetChannelEnabled(channelInfo, newVal)` |  | ✅ | ✅ |  |
| `C_TTSSettings.SetChannelKeyEnabled(channelKey, newVal)` |  | ✅ | ✅ |  |
| `C_TTSSettings.SetChatTypeEnabled(chatName, newVal)` |  | ✅ | ✅ |  |
| `C_TTSSettings.SetDefaultSettings()` |  | ✅ | ✅ |  |
| `C_TTSSettings.SetSetting(setting, newVal)` |  | ✅ | ✅ |  |
| `C_TTSSettings.SetSpeechRate(newVal)` |  | ✅ | ✅ |  |
| `C_TTSSettings.SetSpeechVolume(newVal)` |  | ✅ | ✅ |  |
| `C_TTSSettings.SetVoiceOption(voiceType, voiceID)` |  | ✅ | ✅ |  |
| `C_TTSSettings.SetVoiceOptionName(voiceType, voiceName)` |  | ✅ | ✅ |  |
| `C_TTSSettings.ShouldOverrideMessage(language, messageText)` | overrideMessage | ✅ | ✅ |  |

### Signatures

#### C_TTSSettings.GetChannelEnabled
```lua
C_TTSSettings.GetChannelEnabled(channelInfo: ChatChannelInfo) -> enabled: bool
```
Flags: secret args only when untainted

#### C_TTSSettings.GetCharacterSettingsSaved
```lua
C_TTSSettings.GetCharacterSettingsSaved() -> settingsBeenSaved: bool
```

#### C_TTSSettings.GetChatTypeEnabled
```lua
C_TTSSettings.GetChatTypeEnabled(chatName: cstring) -> enabled: bool
```
Flags: secret args only when untainted

#### C_TTSSettings.GetSetting
```lua
C_TTSSettings.GetSetting(setting: TtsBoolSetting) -> enabled: bool
```
Flags: secret args only when untainted

#### C_TTSSettings.GetSpeechRate
```lua
C_TTSSettings.GetSpeechRate() -> rate: number
```

#### C_TTSSettings.GetSpeechVolume
```lua
C_TTSSettings.GetSpeechVolume() -> volume: number
```

#### C_TTSSettings.GetVoiceOptionID
```lua
C_TTSSettings.GetVoiceOptionID(voiceType: TtsVoiceType) -> voiceID: number
```
Flags: secret args only when untainted

#### C_TTSSettings.GetVoiceOptionName
```lua
C_TTSSettings.GetVoiceOptionName(voiceType: TtsVoiceType) -> voiceName: cstring
```
Flags: secret args only when untainted

#### C_TTSSettings.MarkCharacterSettingsSaved
```lua
C_TTSSettings.MarkCharacterSettingsSaved()
```

#### C_TTSSettings.SetChannelEnabled
```lua
C_TTSSettings.SetChannelEnabled(channelInfo: ChatChannelInfo, newVal: bool)
```
Flags: secret args only when untainted

#### C_TTSSettings.SetChannelKeyEnabled
```lua
C_TTSSettings.SetChannelKeyEnabled(channelKey: string, newVal: bool)
```
Flags: secret args only when untainted

#### C_TTSSettings.SetChatTypeEnabled
```lua
C_TTSSettings.SetChatTypeEnabled(chatName: cstring, newVal: bool)
```
Flags: secret args only when untainted

#### C_TTSSettings.SetDefaultSettings
```lua
C_TTSSettings.SetDefaultSettings()
```

#### C_TTSSettings.SetSetting
```lua
C_TTSSettings.SetSetting(setting: TtsBoolSetting, newVal: bool)
```
Flags: secret args only when untainted

#### C_TTSSettings.SetSpeechRate
```lua
C_TTSSettings.SetSpeechRate(newVal: number)
```
Flags: secret args only when untainted

#### C_TTSSettings.SetSpeechVolume
```lua
C_TTSSettings.SetSpeechVolume(newVal: number)
```
Flags: secret args only when untainted

#### C_TTSSettings.SetVoiceOption
```lua
C_TTSSettings.SetVoiceOption(voiceType: TtsVoiceType, voiceID: number)
```
Flags: secret args only when untainted

#### C_TTSSettings.SetVoiceOptionName
```lua
C_TTSSettings.SetVoiceOptionName(voiceType: TtsVoiceType, voiceName: string)
```
Flags: secret args only when untainted

#### C_TTSSettings.ShouldOverrideMessage
```lua
C_TTSSettings.ShouldOverrideMessage(language: number, messageText: string) -> overrideMessage: bool
```
Flags: secret args only when untainted

