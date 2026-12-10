# VoiceChat (`C_VoiceChat`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_VoiceChat.ActivateChannel(channelID)` |  | ✅ | ✅ |  |
| `C_VoiceChat.ActivateChannelTranscription(channelID)` |  | ✅ | ✅ |  |
| `C_VoiceChat.BeginLocalCapture(listenToLocalUser)` |  | ✅ | ✅ | restricted |
| `C_VoiceChat.CanAccessSettings()` | canAccess | ✅ | ✅ |  |
| `C_VoiceChat.CanPlayerUseVoiceChat()` | canUseVoiceChat | ✅ | ✅ |  |
| `C_VoiceChat.CreateChannel(channelDisplayName)` | status | ✅ | ✅ |  |
| `C_VoiceChat.DeactivateChannel(channelID)` |  | ✅ | ✅ |  |
| `C_VoiceChat.DeactivateChannelTranscription(channelID)` |  | ✅ | ✅ |  |
| `C_VoiceChat.EndLocalCapture()` |  | ✅ | ✅ |  |
| `C_VoiceChat.GetActiveChannelID()` | channelID | ✅ | ✅ |  |
| `C_VoiceChat.GetActiveChannelType()` | channelType | ✅ | ✅ |  |
| `C_VoiceChat.GetActiveVoiceProviderID()` | activeVoiceProviderID | ✅ | ✅ |  |
| `C_VoiceChat.GetAvailableInputDevices()` | inputDevices | ✅ | ✅ |  |
| `C_VoiceChat.GetAvailableOutputDevices()` | outputDevices | ✅ | ✅ |  |
| `C_VoiceChat.GetChannel(channelID)` | channel | ✅ | ✅ | secret in chat lockdown |
| `C_VoiceChat.GetChannelForChannelType(channelType)` | channel | ✅ | ✅ | secret in chat lockdown |
| `C_VoiceChat.GetChannelForCommunityStream(clubId, streamId)` | channel | ✅ | ✅ | secret in chat lockdown |
| `C_VoiceChat.GetCommunicationMode()` | communicationMode | ✅ | ✅ |  |
| `C_VoiceChat.GetCurrentVoiceChatConnectionStatusCode()` | statusCode | ✅ | ✅ |  |
| `C_VoiceChat.GetInputVolume()` | volume | ✅ | ✅ |  |
| `C_VoiceChat.GetJoinClubVoiceChannelError(clubId)` | errorReason | ✅ | ✅ |  |
| `C_VoiceChat.GetLocalPlayerActiveChannelMemberInfo()` | memberInfo | ✅ | ✅ |  |
| `C_VoiceChat.GetLocalPlayerMemberID(channelID)` | memberID | ✅ | ✅ |  |
| `C_VoiceChat.GetMasterVolumeScale()` | scale | ✅ | ✅ |  |
| `C_VoiceChat.GetMemberGUID(memberID, channelID)` | memberGUID | ✅ | ✅ | secret in chat lockdown |
| `C_VoiceChat.GetMemberID(channelID, memberGUID)` | memberID | ✅ | ✅ | secret in chat lockdown |
| `C_VoiceChat.GetMemberInfo(memberID, channelID)` | memberInfo | ✅ | ✅ | secret in chat lockdown |
| `C_VoiceChat.GetMemberName(memberID, channelID)` | memberName | ✅ | ✅ | secret in chat lockdown |
| `C_VoiceChat.GetMemberVolume(playerLocation)` | volume | ✅ | ✅ |  |
| `C_VoiceChat.GetOutputVolume()` | volume | ✅ | ✅ |  |
| `C_VoiceChat.GetPTTButtonPressedState()` | isPressed | ✅ | ✅ |  |
| `C_VoiceChat.GetProcesses()` | processes | ✅ | ✅ |  |
| `C_VoiceChat.GetPushToTalkBinding()` | keys | ✅ | ✅ |  |
| `C_VoiceChat.GetRemoteTtsVoices()` | ttsVoices | ✅ | ✅ |  |
| `C_VoiceChat.GetTtsVoices()` | ttsVoices | ✅ | ✅ |  |
| `C_VoiceChat.GetVADSensitivity()` | sensitivity | ✅ | ✅ |  |
| `C_VoiceChat.IsChannelJoinPending(channelType, [clubId], [streamId])` | isPending | ✅ | ✅ |  |
| `C_VoiceChat.IsDeafened()` | isDeafened | ✅ | ✅ |  |
| `C_VoiceChat.IsEnabled()` | isEnabled | ✅ | ✅ |  |
| `C_VoiceChat.IsLoggedIn()` | isLoggedIn | ✅ | ✅ |  |
| `C_VoiceChat.IsMemberLocalPlayer(memberID, channelID)` | isLocalPlayer | ✅ | ✅ |  |
| `C_VoiceChat.IsMemberMuted(playerLocation)` | mutedForMe | ✅ | ✅ |  |
| `C_VoiceChat.IsMemberMutedForAll(memberID, channelID)` | mutedForAll | ✅ | ✅ | secret in chat lockdown |
| `C_VoiceChat.IsMemberSilenced(memberID, channelID)` | silenced | ✅ | ✅ | secret in chat lockdown |
| `C_VoiceChat.IsMuted()` | isMuted | ✅ | ✅ |  |
| `C_VoiceChat.IsParentalDisabled()` | isParentalDisabled | ✅ | ✅ |  |
| `C_VoiceChat.IsParentalMuted()` | isParentalMuted | ✅ | ✅ |  |
| `C_VoiceChat.IsPartyLeaderInVoiceChat()` | isPartyLeaderInVoiceChat | ✅ | ❌ |  |
| `C_VoiceChat.IsPlayerUsingVoice(playerLocation)` | isUsingVoice | ✅ | ✅ |  |
| `C_VoiceChat.IsSilenced()` | isSilenced | ✅ | ✅ |  |
| `C_VoiceChat.IsSpeakForMeActive()` | isActive | ✅ | ✅ |  |
| `C_VoiceChat.IsSpeakForMeAllowed()` | isAllowed | ✅ | ✅ |  |
| `C_VoiceChat.IsTranscribing()` | isTranscribing | ✅ | ✅ |  |
| `C_VoiceChat.IsTranscriptionAllowed()` | isAllowed | ✅ | ✅ |  |
| `C_VoiceChat.IsVoiceChatConnected()` | connected | ✅ | ✅ |  |
| `C_VoiceChat.LeaveChannel(channelID)` |  | ✅ | ✅ |  |
| `C_VoiceChat.Login([channelType])` | status | ✅ | ✅ |  |
| `C_VoiceChat.Logout()` | status | ✅ | ✅ |  |
| `C_VoiceChat.MarkChannelsDiscovered()` |  | ✅ | ✅ |  |
| `C_VoiceChat.RequestJoinAndActivateCommunityStreamChannel(clubId, streamId)` |  | ✅ | ✅ |  |
| `C_VoiceChat.RequestJoinChannelByChannelType(channelType, [autoActivate])` |  | ✅ | ✅ |  |
| `C_VoiceChat.RestoreActiveVoiceProvider()` | changed | ✅ | ✅ |  |
| `C_VoiceChat.SetActiveVoiceProvider(voiceProviderID)` | success | ✅ | ✅ |  |
| `C_VoiceChat.SetCommunicationMode(communicationMode)` |  | ✅ | ✅ |  |
| `C_VoiceChat.SetDeafened(isDeafened)` |  | ✅ | ✅ |  |
| `C_VoiceChat.SetInputDevice(deviceID)` |  | ✅ | ✅ |  |
| `C_VoiceChat.SetInputVolume(volume)` |  | ✅ | ✅ |  |
| `C_VoiceChat.SetMasterVolumeScale(scale)` |  | ✅ | ✅ |  |
| `C_VoiceChat.SetMemberMuted(playerLocation, muted)` |  | ✅ | ✅ |  |
| `C_VoiceChat.SetMemberVolume(playerLocation, volume)` |  | ✅ | ✅ |  |
| `C_VoiceChat.SetMuted(isMuted)` |  | ✅ | ✅ |  |
| `C_VoiceChat.SetOutputDevice(deviceID)` |  | ✅ | ✅ |  |
| `C_VoiceChat.SetOutputVolume(volume)` |  | ✅ | ✅ |  |
| `C_VoiceChat.SetPortraitTexture(textureObject, memberID, channelID)` |  | ✅ | ✅ |  |
| `C_VoiceChat.SetPushToTalkBinding(keys)` |  | ✅ | ✅ |  |
| `C_VoiceChat.SetVADSensitivity(sensitivity)` |  | ✅ | ✅ |  |
| `C_VoiceChat.ShouldDiscoverChannels()` | shouldDiscoverChannels | ✅ | ✅ |  |
| `C_VoiceChat.SpeakRemoteTextSample(text)` |  | ✅ | ✅ |  |
| `C_VoiceChat.SpeakText(voiceID, text, rate, volume, overlap)` |  | ✅ | ✅ | secret args ok |
| `C_VoiceChat.StopSpeakingText()` |  | ✅ | ✅ |  |
| `C_VoiceChat.ToggleDeafened()` |  | ✅ | ✅ |  |
| `C_VoiceChat.ToggleMemberMuted(playerLocation)` |  | ✅ | ✅ |  |
| `C_VoiceChat.ToggleMuted()` |  | ✅ | ✅ |  |

### Signatures

#### C_VoiceChat.ActivateChannel
```lua
C_VoiceChat.ActivateChannel(channelID: VoiceChatID)
```
Flags: secret args only when untainted

#### C_VoiceChat.ActivateChannelTranscription
```lua
C_VoiceChat.ActivateChannelTranscription(channelID: VoiceChatID)
```
Flags: secret args only when untainted

#### C_VoiceChat.BeginLocalCapture
```lua
C_VoiceChat.BeginLocalCapture(listenToLocalUser: bool)
```
Flags: restricted, secret args only when untainted

#### C_VoiceChat.CanAccessSettings
```lua
C_VoiceChat.CanAccessSettings() -> canAccess: bool
```

#### C_VoiceChat.CanPlayerUseVoiceChat
```lua
C_VoiceChat.CanPlayerUseVoiceChat() -> canUseVoiceChat: bool
```

#### C_VoiceChat.CreateChannel
```lua
C_VoiceChat.CreateChannel(channelDisplayName: cstring) -> status: VoiceChatStatusCode
```
Flags: secret args only when untainted

#### C_VoiceChat.DeactivateChannel
```lua
C_VoiceChat.DeactivateChannel(channelID: VoiceChatID)
```
Flags: secret args only when untainted

#### C_VoiceChat.DeactivateChannelTranscription
```lua
C_VoiceChat.DeactivateChannelTranscription(channelID: VoiceChatID)
```
Flags: secret args only when untainted

#### C_VoiceChat.EndLocalCapture
```lua
C_VoiceChat.EndLocalCapture()
```

#### C_VoiceChat.GetActiveChannelID
```lua
C_VoiceChat.GetActiveChannelID() -> channelID: VoiceChatID?
```

#### C_VoiceChat.GetActiveChannelType
```lua
C_VoiceChat.GetActiveChannelType() -> channelType: ChatChannelType?
```

#### C_VoiceChat.GetActiveVoiceProviderID
```lua
C_VoiceChat.GetActiveVoiceProviderID() -> activeVoiceProviderID: VoiceProviderID
```

#### C_VoiceChat.GetAvailableInputDevices
```lua
C_VoiceChat.GetAvailableInputDevices() -> inputDevices: VoiceAudioDevice[]?
```

#### C_VoiceChat.GetAvailableOutputDevices
```lua
C_VoiceChat.GetAvailableOutputDevices() -> outputDevices: VoiceAudioDevice[]?
```

#### C_VoiceChat.GetChannel
```lua
C_VoiceChat.GetChannel(channelID: VoiceChatID) -> channel: VoiceChatChannel
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_VoiceChat.GetChannelForChannelType
```lua
C_VoiceChat.GetChannelForChannelType(channelType: ChatChannelType) -> channel: VoiceChatChannel
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_VoiceChat.GetChannelForCommunityStream
```lua
C_VoiceChat.GetChannelForCommunityStream(clubId: ClubId, streamId: ClubStreamId) -> channel: VoiceChatChannel
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_VoiceChat.GetCommunicationMode
```lua
C_VoiceChat.GetCommunicationMode() -> communicationMode: CommunicationMode?
```

#### C_VoiceChat.GetCurrentVoiceChatConnectionStatusCode
```lua
C_VoiceChat.GetCurrentVoiceChatConnectionStatusCode() -> statusCode: VoiceChatStatusCode?
```

#### C_VoiceChat.GetInputVolume
```lua
C_VoiceChat.GetInputVolume() -> volume: number?
```

#### C_VoiceChat.GetJoinClubVoiceChannelError
```lua
C_VoiceChat.GetJoinClubVoiceChannelError(clubId: ClubId) -> errorReason: VoiceChannelErrorReason?
```
Flags: secret args only when untainted

#### C_VoiceChat.GetLocalPlayerActiveChannelMemberInfo
```lua
C_VoiceChat.GetLocalPlayerActiveChannelMemberInfo() -> memberInfo: VoiceChatMember?
```

#### C_VoiceChat.GetLocalPlayerMemberID
```lua
C_VoiceChat.GetLocalPlayerMemberID(channelID: VoiceChatID) -> memberID: VoiceChatID?
```
Flags: secret args only when untainted

#### C_VoiceChat.GetMasterVolumeScale
```lua
C_VoiceChat.GetMasterVolumeScale() -> scale: number
```

#### C_VoiceChat.GetMemberGUID
```lua
C_VoiceChat.GetMemberGUID(memberID: VoiceChatID, channelID: VoiceChatID) -> memberGUID: WOWGUID
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_VoiceChat.GetMemberID
```lua
C_VoiceChat.GetMemberID(channelID: VoiceChatID, memberGUID: WOWGUID) -> memberID: VoiceChatID?
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_VoiceChat.GetMemberInfo
```lua
C_VoiceChat.GetMemberInfo(memberID: VoiceChatID, channelID: VoiceChatID) -> memberInfo: VoiceChatMember?
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_VoiceChat.GetMemberName
```lua
C_VoiceChat.GetMemberName(memberID: VoiceChatID, channelID: VoiceChatID) -> memberName: string?
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_VoiceChat.GetMemberVolume
```lua
C_VoiceChat.GetMemberVolume(playerLocation: PlayerLocationMixin) -> volume: number?
```
Flags: secret args only when untainted

#### C_VoiceChat.GetOutputVolume
```lua
C_VoiceChat.GetOutputVolume() -> volume: number?
```

#### C_VoiceChat.GetPTTButtonPressedState
```lua
C_VoiceChat.GetPTTButtonPressedState() -> isPressed: bool?
```

#### C_VoiceChat.GetProcesses
```lua
C_VoiceChat.GetProcesses() -> processes: VoiceChatProcess[]
```

#### C_VoiceChat.GetPushToTalkBinding
```lua
C_VoiceChat.GetPushToTalkBinding() -> keys: string[]?
```

#### C_VoiceChat.GetRemoteTtsVoices
```lua
C_VoiceChat.GetRemoteTtsVoices() -> ttsVoices: VoiceTtsVoiceType[]
```

#### C_VoiceChat.GetTtsVoices
```lua
C_VoiceChat.GetTtsVoices() -> ttsVoices: VoiceTtsVoiceType[]
```

#### C_VoiceChat.GetVADSensitivity
```lua
C_VoiceChat.GetVADSensitivity() -> sensitivity: number?
```

#### C_VoiceChat.IsChannelJoinPending
```lua
C_VoiceChat.IsChannelJoinPending(channelType: ChatChannelType, clubId: ClubId?, streamId: ClubStreamId?) -> isPending: bool
```
Flags: secret args only when untainted

#### C_VoiceChat.IsDeafened
```lua
C_VoiceChat.IsDeafened() -> isDeafened: bool?
```

#### C_VoiceChat.IsEnabled
```lua
C_VoiceChat.IsEnabled() -> isEnabled: bool
```

#### C_VoiceChat.IsLoggedIn
```lua
C_VoiceChat.IsLoggedIn() -> isLoggedIn: bool
```

#### C_VoiceChat.IsMemberLocalPlayer
```lua
C_VoiceChat.IsMemberLocalPlayer(memberID: VoiceChatID, channelID: VoiceChatID) -> isLocalPlayer: bool
```
Flags: secret args only when untainted

#### C_VoiceChat.IsMemberMuted
```lua
C_VoiceChat.IsMemberMuted(playerLocation: PlayerLocationMixin) -> mutedForMe: bool?
```
Flags: secret args only when untainted

#### C_VoiceChat.IsMemberMutedForAll
```lua
C_VoiceChat.IsMemberMutedForAll(memberID: VoiceChatID, channelID: VoiceChatID) -> mutedForAll: bool?
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_VoiceChat.IsMemberSilenced
```lua
C_VoiceChat.IsMemberSilenced(memberID: VoiceChatID, channelID: VoiceChatID) -> silenced: bool?
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_VoiceChat.IsMuted
```lua
C_VoiceChat.IsMuted() -> isMuted: bool?
```

#### C_VoiceChat.IsParentalDisabled
```lua
C_VoiceChat.IsParentalDisabled() -> isParentalDisabled: bool
```

#### C_VoiceChat.IsParentalMuted
```lua
C_VoiceChat.IsParentalMuted() -> isParentalMuted: bool
```

#### C_VoiceChat.IsPartyLeaderInVoiceChat
```lua
C_VoiceChat.IsPartyLeaderInVoiceChat() -> isPartyLeaderInVoiceChat: bool
```
Not in Forever.

#### C_VoiceChat.IsPlayerUsingVoice
```lua
C_VoiceChat.IsPlayerUsingVoice(playerLocation: PlayerLocationMixin) -> isUsingVoice: bool
```
Flags: secret args only when untainted

#### C_VoiceChat.IsSilenced
```lua
C_VoiceChat.IsSilenced() -> isSilenced: bool?
```

#### C_VoiceChat.IsSpeakForMeActive
```lua
C_VoiceChat.IsSpeakForMeActive() -> isActive: bool
```

#### C_VoiceChat.IsSpeakForMeAllowed
```lua
C_VoiceChat.IsSpeakForMeAllowed() -> isAllowed: bool
```

#### C_VoiceChat.IsTranscribing
```lua
C_VoiceChat.IsTranscribing() -> isTranscribing: bool
```

#### C_VoiceChat.IsTranscriptionAllowed
```lua
C_VoiceChat.IsTranscriptionAllowed() -> isAllowed: bool
```

#### C_VoiceChat.IsVoiceChatConnected
```lua
C_VoiceChat.IsVoiceChatConnected() -> connected: bool
```

#### C_VoiceChat.LeaveChannel
```lua
C_VoiceChat.LeaveChannel(channelID: VoiceChatID)
```
Flags: secret args only when untainted

#### C_VoiceChat.Login
```lua
C_VoiceChat.Login(channelType: ChatChannelType?) -> status: VoiceChatStatusCode
```
Flags: secret args only when untainted

#### C_VoiceChat.Logout
```lua
C_VoiceChat.Logout() -> status: VoiceChatStatusCode
```

#### C_VoiceChat.MarkChannelsDiscovered
> Once the UI has enumerated all channels, use this to reset the channel discovery state, it will be updated again if appropriate
```lua
C_VoiceChat.MarkChannelsDiscovered()
```

#### C_VoiceChat.RequestJoinAndActivateCommunityStreamChannel
```lua
C_VoiceChat.RequestJoinAndActivateCommunityStreamChannel(clubId: ClubId, streamId: ClubStreamId)
```
Flags: secret args only when untainted

#### C_VoiceChat.RequestJoinChannelByChannelType
```lua
C_VoiceChat.RequestJoinChannelByChannelType(channelType: ChatChannelType, autoActivate: bool?)
```
Flags: secret args only when untainted

#### C_VoiceChat.RestoreActiveVoiceProvider
> Changes the active voice provider to the party voice provider, or to the preferred voice provider when the party has none.
```lua
C_VoiceChat.RestoreActiveVoiceProvider() -> changed: bool
```

#### C_VoiceChat.SetActiveVoiceProvider
> Changes the active voice provider without changing the preferred voice provider.
```lua
C_VoiceChat.SetActiveVoiceProvider(voiceProviderID: VoiceProviderID) -> success: bool
```
Flags: secret args only when untainted

#### C_VoiceChat.SetCommunicationMode
```lua
C_VoiceChat.SetCommunicationMode(communicationMode: CommunicationMode)
```
Flags: secret args only when untainted

#### C_VoiceChat.SetDeafened
```lua
C_VoiceChat.SetDeafened(isDeafened: bool)
```
Flags: secret args only when untainted

#### C_VoiceChat.SetInputDevice
```lua
C_VoiceChat.SetInputDevice(deviceID: string)
```
Flags: secret args only when untainted

#### C_VoiceChat.SetInputVolume
```lua
C_VoiceChat.SetInputVolume(volume: number)
```
Flags: secret args only when untainted

#### C_VoiceChat.SetMasterVolumeScale
```lua
C_VoiceChat.SetMasterVolumeScale(scale: number)
```
Flags: secret args only when untainted

#### C_VoiceChat.SetMemberMuted
```lua
C_VoiceChat.SetMemberMuted(playerLocation: PlayerLocationMixin, muted: bool)
```
Flags: secret args only when untainted

#### C_VoiceChat.SetMemberVolume
> Adjusts member volume across all channels
```lua
C_VoiceChat.SetMemberVolume(playerLocation: PlayerLocationMixin, volume: number)
```
Flags: secret args only when untainted

#### C_VoiceChat.SetMuted
```lua
C_VoiceChat.SetMuted(isMuted: bool)
```
Flags: secret args only when untainted

#### C_VoiceChat.SetOutputDevice
```lua
C_VoiceChat.SetOutputDevice(deviceID: string)
```
Flags: secret args only when untainted

#### C_VoiceChat.SetOutputVolume
```lua
C_VoiceChat.SetOutputVolume(volume: number)
```
Flags: secret args only when untainted

#### C_VoiceChat.SetPortraitTexture
```lua
C_VoiceChat.SetPortraitTexture(textureObject: SimpleTexture, memberID: VoiceChatID, channelID: VoiceChatID)
```
Flags: secret args only when untainted

#### C_VoiceChat.SetPushToTalkBinding
```lua
C_VoiceChat.SetPushToTalkBinding(keys: string[])
```
Flags: secret args only when untainted

#### C_VoiceChat.SetVADSensitivity
```lua
C_VoiceChat.SetVADSensitivity(sensitivity: number)
```
Flags: secret args only when untainted

#### C_VoiceChat.ShouldDiscoverChannels
> Use this while loading to determine if the UI should attempt to rediscover the previously joined/active voice channels
```lua
C_VoiceChat.ShouldDiscoverChannels() -> shouldDiscoverChannels: bool
```

#### C_VoiceChat.SpeakRemoteTextSample
```lua
C_VoiceChat.SpeakRemoteTextSample(text: string)
```
Flags: secret args only when untainted

#### C_VoiceChat.SpeakText
> SpeakText also supports XML TTS tags on Windows including bookmarks - see SAPI XML TTS Tutorial in Microsoft's online documentation for more information.
```lua
C_VoiceChat.SpeakText(voiceID: number, text: cstring, rate: number, volume: number, overlap: bool)
```
Flags: secret args ok

#### C_VoiceChat.StopSpeakingText
```lua
C_VoiceChat.StopSpeakingText()
```

#### C_VoiceChat.ToggleDeafened
```lua
C_VoiceChat.ToggleDeafened()
```

#### C_VoiceChat.ToggleMemberMuted
```lua
C_VoiceChat.ToggleMemberMuted(playerLocation: PlayerLocationMixin)
```
Flags: secret args only when untainted

#### C_VoiceChat.ToggleMuted
```lua
C_VoiceChat.ToggleMuted()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `VOICE_CHAT_ACTIVE_INPUT_DEVICE_UPDATED` |  | ✅ | ✅ |  |
| `VOICE_CHAT_ACTIVE_OUTPUT_DEVICE_UPDATED` |  | ✅ | ✅ |  |
| `VOICE_CHAT_ACTIVE_VOICE_PROVIDER_CHANGED` | voiceProviderID | ✅ | ✅ |  |
| `VOICE_CHAT_AUDIO_CAPTURE_ENERGY` | isSpeaking, energy | ✅ | ✅ |  |
| `VOICE_CHAT_AUDIO_CAPTURE_STARTED` |  | ✅ | ✅ |  |
| `VOICE_CHAT_AUDIO_CAPTURE_STOPPED` |  | ✅ | ✅ |  |
| `VOICE_CHAT_CHANNEL_ACTIVATED` | channelID | ✅ | ✅ |  |
| `VOICE_CHAT_CHANNEL_DEACTIVATED` | channelID | ✅ | ✅ |  |
| `VOICE_CHAT_CHANNEL_DISPLAY_NAME_CHANGED` | channelID, channelDisplayName | ✅ | ✅ | secret in chat lockdown |
| `VOICE_CHAT_CHANNEL_JOINED` | status, channelID, channelType, clubId, streamId | ✅ | ✅ |  |
| `VOICE_CHAT_CHANNEL_MEMBER_ACTIVE_STATE_CHANGED` | memberID, channelID, isActive | ✅ | ✅ | secret in chat lockdown |
| `VOICE_CHAT_CHANNEL_MEMBER_ADDED` | memberID, channelID | ✅ | ✅ | secret in chat lockdown |
| `VOICE_CHAT_CHANNEL_MEMBER_ENERGY_CHANGED` | memberID, channelID, speakingEnergy | ✅ | ✅ | secret in chat lockdown |
| `VOICE_CHAT_CHANNEL_MEMBER_GUID_UPDATED` | memberID, channelID | ✅ | ✅ | secret in chat lockdown |
| `VOICE_CHAT_CHANNEL_MEMBER_MUTE_FOR_ALL_CHANGED` | memberID, channelID, isMutedForAll | ✅ | ✅ | secret in chat lockdown |
| `VOICE_CHAT_CHANNEL_MEMBER_MUTE_FOR_ME_CHANGED` | memberID, channelID, isMutedForMe | ✅ | ✅ |  |
| `VOICE_CHAT_CHANNEL_MEMBER_REMOVED` | memberID, channelID | ✅ | ✅ | secret in chat lockdown |
| `VOICE_CHAT_CHANNEL_MEMBER_SILENCED_CHANGED` | memberID, channelID, isSilenced | ✅ | ✅ | secret in chat lockdown |
| `VOICE_CHAT_CHANNEL_MEMBER_SPEAKING_STATE_CHANGED` | memberID, channelID, isSpeaking | ✅ | ✅ | secret in chat lockdown |
| `VOICE_CHAT_CHANNEL_MEMBER_STT_MESSAGE` | memberID, channelID, message, language | ✅ | ✅ | secret in chat lockdown |
| `VOICE_CHAT_CHANNEL_MEMBER_VOLUME_CHANGED` | memberID, channelID, volume | ✅ | ✅ | secret in chat lockdown |
| `VOICE_CHAT_CHANNEL_MUTE_STATE_CHANGED` | channelID, isMuted | ✅ | ✅ |  |
| `VOICE_CHAT_CHANNEL_PTT_CHANGED` | channelID, pushToTalkSetting | ✅ | ✅ |  |
| `VOICE_CHAT_CHANNEL_REMOVED` | channelID | ✅ | ✅ |  |
| `VOICE_CHAT_CHANNEL_TRANSCRIBING_CHANGED` | channelID, isTranscribing | ✅ | ✅ |  |
| `VOICE_CHAT_CHANNEL_TRANSMIT_CHANGED` | channelID, isTransmitting | ✅ | ✅ |  |
| `VOICE_CHAT_CHANNEL_VOLUME_CHANGED` | channelID, volume | ✅ | ✅ |  |
| `VOICE_CHAT_COMMUNICATION_MODE_CHANGED` | communicationMode | ✅ | ✅ |  |
| `VOICE_CHAT_CONNECTION_SUCCESS` |  | ✅ | ✅ |  |
| `VOICE_CHAT_DEAFENED_CHANGED` | isDeafened | ✅ | ✅ |  |
| `VOICE_CHAT_DISCORD_SETTINGS_UPDATED` |  | ✅ | ✅ |  |
| `VOICE_CHAT_ERROR` | platformCode, statusCode | ✅ | ✅ |  |
| `VOICE_CHAT_INPUT_DEVICES_UPDATED` |  | ✅ | ✅ |  |
| `VOICE_CHAT_LOGIN` | status | ✅ | ✅ |  |
| `VOICE_CHAT_LOGOUT` | status | ✅ | ✅ |  |
| `VOICE_CHAT_MUTED_CHANGED` | isMuted | ✅ | ✅ |  |
| `VOICE_CHAT_OUTPUT_DEVICES_UPDATED` |  | ✅ | ✅ |  |
| `VOICE_CHAT_PENDING_CHANNEL_JOIN_STATE` | channelType, clubId, streamId, pendingJoin | ✅ | ✅ |  |
| `VOICE_CHAT_PTT_BUTTON_PRESSED_STATE_CHANGED` | isPressed | ✅ | ✅ |  |
| `VOICE_CHAT_SILENCED_CHANGED` | isSilenced | ✅ | ✅ |  |
| `VOICE_CHAT_SPEAK_FOR_ME_ACTIVE_STATUS_UPDATED` |  | ✅ | ✅ |  |
| `VOICE_CHAT_SPEAK_FOR_ME_FEATURE_STATUS_UPDATED` |  | ✅ | ✅ |  |
| `VOICE_CHAT_TTS_PLAYBACK_BOOKMARK` | utteranceID, bookmarkName | ✅ | ✅ |  |
| `VOICE_CHAT_TTS_PLAYBACK_FAILED` | utteranceID, status | ✅ | ✅ |  |
| `VOICE_CHAT_TTS_PLAYBACK_FINISHED` | utteranceID | ✅ | ✅ |  |
| `VOICE_CHAT_TTS_PLAYBACK_STARTED` | utteranceID | ✅ | ✅ |  |
| `VOICE_CHAT_TTS_SPEAK_TEXT_UPDATE` | status, utteranceID | ✅ | ✅ |  |
| `VOICE_CHAT_TTS_VOICES_UPDATE` |  | ✅ | ✅ |  |
| `VOICE_CHAT_VAD_SETTINGS_UPDATED` |  | ✅ | ✅ |  |
| `VOICE_CHAT_VOICE_PROVIDERS_AVAILABLE_CHANGED` |  | ✅ | ✅ |  |
| `VOICE_CHAT_VOICE_PROVIDER_CHANGED` | voiceProviderID | ✅ | ✅ |  |

## Tables (enums and structures)

### CommunicationMode (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `PushToTalk` | CommunicationMode | = 0 |
| `OpenMic` | CommunicationMode | = 1 |

### VoiceAudioDevice (Structure)
| Field | Type | Notes |
|---|---|---|
| `deviceID` | string |  |
| `displayName` | string |  |
| `isActive` | bool |  |
| `isSystemDefault` | bool |  |
| `isCommsDefault` | bool |  |

### VoiceChannelErrorReason (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Unknown` | VoiceChannelErrorReason | = 0 |
| `IsBattleNetChannel` | VoiceChannelErrorReason | = 1 |

### VoiceChatChannel (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `channelID` | VoiceChatID |  |
| `channelType` | ChatChannelType |  |
| `clubId` | ClubId |  |
| `streamId` | ClubStreamId |  |
| `volume` | number |  |
| `isActive` | bool |  |
| `isMuted` | bool |  |
| `isTransmitting` | bool |  |
| `isTranscribing` | bool |  |
| `members` | VoiceChatMember[] |  |

### VoiceChatMember (Structure)
| Field | Type | Notes |
|---|---|---|
| `energy` | number |  |
| `memberID` | VoiceChatID |  |
| `isActive` | bool |  |
| `isSpeaking` | bool |  |
| `isMutedForAll` | bool |  |
| `isSilenced` | bool |  |

### VoiceChatProcess (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `channels` | VoiceChatChannel[] |  |

### VoiceChatStatusCode (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Success` | VoiceChatStatusCode | = 0 |
| `OperationPending` | VoiceChatStatusCode | = 1 |
| `TooManyRequests` | VoiceChatStatusCode | = 2 |
| `LoginProhibited` | VoiceChatStatusCode | = 3 |
| `ClientNotInitialized` | VoiceChatStatusCode | = 4 |
| `ClientNotLoggedIn` | VoiceChatStatusCode | = 5 |
| `ClientAlreadyLoggedIn` | VoiceChatStatusCode | = 6 |
| `ChannelNameTooShort` | VoiceChatStatusCode | = 7 |
| `ChannelNameTooLong` | VoiceChatStatusCode | = 8 |
| `ChannelAlreadyExists` | VoiceChatStatusCode | = 9 |
| `AlreadyInChannel` | VoiceChatStatusCode | = 10 |
| `TargetNotFound` | VoiceChatStatusCode | = 11 |
| `Failure` | VoiceChatStatusCode | = 12 |
| `ServiceLost` | VoiceChatStatusCode | = 13 |
| `UnableToLaunchProxy` | VoiceChatStatusCode | = 14 |
| `ProxyConnectionTimeOut` | VoiceChatStatusCode | = 15 |
| `ProxyConnectionUnableToConnect` | VoiceChatStatusCode | = 16 |
| `ProxyConnectionUnexpectedDisconnect` | VoiceChatStatusCode | = 17 |
| `Disabled` | VoiceChatStatusCode | = 18 |
| `UnsupportedChatChannelType` | VoiceChatStatusCode | = 19 |
| `InvalidCommunityStream` | VoiceChatStatusCode | = 20 |
| `PlayerSilenced` | VoiceChatStatusCode | = 21 |
| `PlayerVoiceChatParentalDisabled` | VoiceChatStatusCode | = 22 |
| `InvalidInputDevice` | VoiceChatStatusCode | = 23 |
| `InvalidOutputDevice` | VoiceChatStatusCode | = 24 |
| `PlayerVoiceChatAgeVerificationRestricted` | VoiceChatStatusCode | = 25 |

### VoiceProviderID (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Legacy` | VoiceProviderID | = 0 |
| `Discord` | VoiceProviderID | = 1 |

### VoiceTtsStatusCode (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Success` | VoiceTtsStatusCode | = 0 |
| `InvalidEngineType` | VoiceTtsStatusCode | = 1 |
| `EngineAllocationFailed` | VoiceTtsStatusCode | = 2 |
| `NotSupported` | VoiceTtsStatusCode | = 3 |
| `MaxCharactersExceeded` | VoiceTtsStatusCode | = 4 |
| `UtteranceBelowMinimumDuration` | VoiceTtsStatusCode | = 5 |
| `InputTextEnqueued` | VoiceTtsStatusCode | = 6 |
| `SdkNotInitialized` | VoiceTtsStatusCode | = 7 |
| `DestinationQueueFull` | VoiceTtsStatusCode | = 8 |
| `EnqueueNotNecessary` | VoiceTtsStatusCode | = 9 |
| `UtteranceNotFound` | VoiceTtsStatusCode | = 10 |
| `ManagerNotFound` | VoiceTtsStatusCode | = 11 |
| `InvalidArgument` | VoiceTtsStatusCode | = 12 |
| `InternalError` | VoiceTtsStatusCode | = 13 |

### VoiceTtsVoiceType (Structure)
| Field | Type | Notes |
|---|---|---|
| `voiceID` | number |  |
| `name` | string |  |

