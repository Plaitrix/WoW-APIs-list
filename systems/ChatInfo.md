# ChatInfo (`C_ChatInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ChatInfo.AreOutgoingAddonChatMessagesRestricted()` | isRestricted | ✅ | ✅ |  |
| `C_ChatInfo.CanPlayerSpeakLanguage(languageId)` | canSpeakLanguage | ✅ | ✅ |  |
| `C_ChatInfo.CancelEmote()` |  | ✅ | ✅ |  |
| `C_ChatInfo.DropCautionaryChatMessage(confirmNumber)` |  | ✅ | ✅ |  |
| `C_ChatInfo.GetChannelInfoFromIdentifier(channelIdentifier)` | info | ✅ | ✅ |  |
| `C_ChatInfo.GetChannelRosterInfo(channelIndex, rosterIndex)` | name, owner, moderator, guid | ✅ | ✅ |  |
| `C_ChatInfo.GetChannelRuleset(channelIndex)` | ruleset | ✅ | ✅ |  |
| `C_ChatInfo.GetChannelRulesetForChannelID(channelID)` | ruleset | ✅ | ✅ |  |
| `C_ChatInfo.GetChannelShortcut(channelIndex)` | shortcut | ✅ | ✅ |  |
| `C_ChatInfo.GetChannelShortcutForChannelID(channelID)` | shortcut | ✅ | ✅ |  |
| `C_ChatInfo.GetChatLineSenderGUID(chatLine)` | guid | ✅ | ✅ | secret in chat lockdown |
| `C_ChatInfo.GetChatLineSenderName(chatLine)` | name | ✅ | ✅ | secret in chat lockdown |
| `C_ChatInfo.GetChatLineText(chatLine)` | text | ✅ | ✅ | secret in chat lockdown |
| `C_ChatInfo.GetChatTypeName(typeID)` | name | ✅ | ✅ |  |
| `C_ChatInfo.GetClubStreamIDs(clubID)` | ids | ✅ | ✅ |  |
| `C_ChatInfo.GetColorForChatType(chatType)` | color | ✅ | ✅ |  |
| `C_ChatInfo.GetGeneralChannelID()` | channelID | ✅ | ✅ |  |
| `C_ChatInfo.GetGeneralChannelLocalID()` | localID | ✅ | ✅ |  |
| `C_ChatInfo.GetMentorChannelID()` | channelID | ✅ | ✅ |  |
| `C_ChatInfo.GetNumActiveChannels()` | numChannels | ✅ | ✅ |  |
| `C_ChatInfo.GetNumReservedChatWindows()` | numReserved | ✅ | ✅ |  |
| `C_ChatInfo.GetRegisteredAddonMessagePrefixes()` | registeredPrefixes | ✅ | ✅ |  |
| `C_ChatInfo.InChatMessagingLockdown()` | isRestricted | ✅ | ✅ |  |
| `C_ChatInfo.IsAddonMessagePrefixRegistered(prefix)` | isRegistered | ✅ | ✅ |  |
| `C_ChatInfo.IsChannelRegional(channelIndex)` | isRegional | ✅ | ✅ |  |
| `C_ChatInfo.IsChannelRegionalForChannelID(channelID)` | isRegional | ✅ | ✅ |  |
| `C_ChatInfo.IsChatLineCensored(chatLine)` | isCensored | ✅ | ✅ |  |
| `C_ChatInfo.IsLoggingChat()` | enabled | ✅ | ✅ |  |
| `C_ChatInfo.IsLoggingCombat()` | enabled, advanced | ✅ | ✅ |  |
| `C_ChatInfo.IsPartyChannelType(channelType)` | isPartyChannelType | ✅ | ✅ |  |
| `C_ChatInfo.IsRegionalServiceAvailable()` | available | ✅ | ✅ |  |
| `C_ChatInfo.IsTimerunningPlayer(playerGUID)` | isTimerunning | ✅ | ✅ | secret args ok |
| `C_ChatInfo.IsValidChatLine([chatLine])` | isValid | ✅ | ✅ |  |
| `C_ChatInfo.IsValidCombatFilterName(name)` | isApproved | ✅ | ✅ |  |
| `C_ChatInfo.PerformEmote(emoteName, [targetName], suppressMoveError)` | success | ✅ | ✅ | restricted |
| `C_ChatInfo.RegisterAddonMessagePrefix(prefix)` | result | ✅ | ✅ |  |
| `C_ChatInfo.ReplaceIconAndGroupExpressions(input, [noIconReplacement], [noGroupReplacement])` | output | ✅ | ✅ | secret args ok |
| `C_ChatInfo.RequestCanLocalWhisperTarget(whisperTarget)` |  | ✅ | ✅ |  |
| `C_ChatInfo.ResetDefaultZoneChannels()` |  | ✅ | ✅ |  |
| `C_ChatInfo.SendAddonMessage(prefix, message, [chatType], [target])` | result | ✅ | ✅ | no secret args |
| `C_ChatInfo.SendAddonMessageLogged(prefix, message, [chatType], [target])` | result | ✅ | ✅ | no secret args |
| `C_ChatInfo.SendCautionaryChatMessage(confirmNumber)` |  | ✅ | ✅ |  |
| `C_ChatInfo.SendChatMessage(message, [chatType], [languageID], [target])` |  | ✅ | ✅ | restricted |
| `C_ChatInfo.SwapChatChannelsByChannelIndex(firstChannelIndex, secondChannelIndex)` |  | ✅ | ✅ |  |
| `C_ChatInfo.UncensorChatLine(chatLine)` |  | ✅ | ✅ |  |

### Signatures

#### C_ChatInfo.AreOutgoingAddonChatMessagesRestricted
> Returns false if addons are allowed to send outgoing chat messages. This is controlled on a realm-by-realm basis (tournament realms allow it), and the ability for addons to receive comms is controlled separately.
```lua
C_ChatInfo.AreOutgoingAddonChatMessagesRestricted() -> isRestricted: bool
```

#### C_ChatInfo.CanPlayerSpeakLanguage
```lua
C_ChatInfo.CanPlayerSpeakLanguage(languageId: number) -> canSpeakLanguage: bool
```
Flags: secret args only when untainted

#### C_ChatInfo.CancelEmote
```lua
C_ChatInfo.CancelEmote()
```

#### C_ChatInfo.DropCautionaryChatMessage
```lua
C_ChatInfo.DropCautionaryChatMessage(confirmNumber: number)
```
Flags: secret args only when untainted

#### C_ChatInfo.GetChannelInfoFromIdentifier
```lua
C_ChatInfo.GetChannelInfoFromIdentifier(channelIdentifier: cstring) -> info: ChatChannelInfo?
```
Flags: secret args only when untainted

#### C_ChatInfo.GetChannelRosterInfo
```lua
C_ChatInfo.GetChannelRosterInfo(channelIndex: luaIndex, rosterIndex: luaIndex) -> name: string, owner: bool, moderator: bool, guid: WOWGUID
```
Flags: secret args only when untainted

#### C_ChatInfo.GetChannelRuleset
```lua
C_ChatInfo.GetChannelRuleset(channelIndex: luaIndex) -> ruleset: ChatChannelRuleset
```
Flags: secret args only when untainted

#### C_ChatInfo.GetChannelRulesetForChannelID
```lua
C_ChatInfo.GetChannelRulesetForChannelID(channelID: number) -> ruleset: ChatChannelRuleset
```
Flags: secret args only when untainted

#### C_ChatInfo.GetChannelShortcut
```lua
C_ChatInfo.GetChannelShortcut(channelIndex: luaIndex) -> shortcut: cstring
```
Flags: secret args only when untainted

#### C_ChatInfo.GetChannelShortcutForChannelID
```lua
C_ChatInfo.GetChannelShortcutForChannelID(channelID: number) -> shortcut: cstring
```
Flags: secret args only when untainted

#### C_ChatInfo.GetChatLineSenderGUID
```lua
C_ChatInfo.GetChatLineSenderGUID(chatLine: number) -> guid: WOWGUID
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_ChatInfo.GetChatLineSenderName
```lua
C_ChatInfo.GetChatLineSenderName(chatLine: number) -> name: string
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_ChatInfo.GetChatLineText
```lua
C_ChatInfo.GetChatLineText(chatLine: number) -> text: string
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_ChatInfo.GetChatTypeName
```lua
C_ChatInfo.GetChatTypeName(typeID: number) -> name: string?
```
Flags: secret args only when untainted

#### C_ChatInfo.GetClubStreamIDs
```lua
C_ChatInfo.GetClubStreamIDs(clubID: ClubId) -> ids: ClubStreamId[]
```
Flags: secret args only when untainted

#### C_ChatInfo.GetColorForChatType
```lua
C_ChatInfo.GetColorForChatType(chatType: cstring) -> color: ColorMixin?
```
Flags: secret args only when untainted

#### C_ChatInfo.GetGeneralChannelID
```lua
C_ChatInfo.GetGeneralChannelID() -> channelID: number
```

#### C_ChatInfo.GetGeneralChannelLocalID
```lua
C_ChatInfo.GetGeneralChannelLocalID() -> localID: number?
```

#### C_ChatInfo.GetMentorChannelID
```lua
C_ChatInfo.GetMentorChannelID() -> channelID: number
```

#### C_ChatInfo.GetNumActiveChannels
```lua
C_ChatInfo.GetNumActiveChannels() -> numChannels: number
```

#### C_ChatInfo.GetNumReservedChatWindows
```lua
C_ChatInfo.GetNumReservedChatWindows() -> numReserved: number
```

#### C_ChatInfo.GetRegisteredAddonMessagePrefixes
```lua
C_ChatInfo.GetRegisteredAddonMessagePrefixes() -> registeredPrefixes: cstring[]
```

#### C_ChatInfo.InChatMessagingLockdown
> Returns true if API security restrictions regarding chat messaging are in effect.
```lua
C_ChatInfo.InChatMessagingLockdown() -> isRestricted: bool
```

#### C_ChatInfo.IsAddonMessagePrefixRegistered
```lua
C_ChatInfo.IsAddonMessagePrefixRegistered(prefix: cstring) -> isRegistered: bool
```
Flags: secret args only when untainted

#### C_ChatInfo.IsChannelRegional
```lua
C_ChatInfo.IsChannelRegional(channelIndex: luaIndex) -> isRegional: bool
```
Flags: secret args only when untainted

#### C_ChatInfo.IsChannelRegionalForChannelID
```lua
C_ChatInfo.IsChannelRegionalForChannelID(channelID: number) -> isRegional: bool
```
Flags: secret args only when untainted

#### C_ChatInfo.IsChatLineCensored
```lua
C_ChatInfo.IsChatLineCensored(chatLine: number) -> isCensored: bool
```
Flags: secret args only when untainted

#### C_ChatInfo.IsLoggingChat
```lua
C_ChatInfo.IsLoggingChat() -> enabled: bool
```

#### C_ChatInfo.IsLoggingCombat
```lua
C_ChatInfo.IsLoggingCombat() -> enabled: bool, advanced: bool
```

#### C_ChatInfo.IsPartyChannelType
```lua
C_ChatInfo.IsPartyChannelType(channelType: ChatChannelType) -> isPartyChannelType: bool
```
Flags: secret args only when untainted

#### C_ChatInfo.IsRegionalServiceAvailable
```lua
C_ChatInfo.IsRegionalServiceAvailable() -> available: bool
```

#### C_ChatInfo.IsTimerunningPlayer
```lua
C_ChatInfo.IsTimerunningPlayer(playerGUID: WOWGUID) -> isTimerunning: bool
```
Flags: secret args ok

#### C_ChatInfo.IsValidChatLine
```lua
C_ChatInfo.IsValidChatLine(chatLine: number?) -> isValid: bool
```
Flags: secret args only when untainted

#### C_ChatInfo.IsValidCombatFilterName
```lua
C_ChatInfo.IsValidCombatFilterName(name: cstring) -> isApproved: bool
```
Flags: secret args only when untainted

#### C_ChatInfo.PerformEmote
```lua
C_ChatInfo.PerformEmote(emoteName: cstring, targetName: cstring?, suppressMoveError: bool) -> success: bool
```
Flags: restricted, secret args only when untainted

#### C_ChatInfo.RegisterAddonMessagePrefix
> Registers interest in addon messages with this prefix, cannot be an empty string.
```lua
C_ChatInfo.RegisterAddonMessagePrefix(prefix: cstring) -> result: RegisterAddonMessagePrefixResult
```
Flags: secret args only when untainted

#### C_ChatInfo.ReplaceIconAndGroupExpressions
```lua
C_ChatInfo.ReplaceIconAndGroupExpressions(input: string, noIconReplacement: bool?, noGroupReplacement: bool?) -> output: string
```
Flags: secret args ok

#### C_ChatInfo.RequestCanLocalWhisperTarget
```lua
C_ChatInfo.RequestCanLocalWhisperTarget(whisperTarget: WOWGUID)
```
Flags: secret args only when untainted

#### C_ChatInfo.ResetDefaultZoneChannels
```lua
C_ChatInfo.ResetDefaultZoneChannels()
```

#### C_ChatInfo.SendAddonMessage
> Sends a text payload to other clients specified by chatChannel and target which are registered to listen for prefix.
```lua
C_ChatInfo.SendAddonMessage(prefix: cstring, message: cstring, chatType: cstring?, target: cstring?) -> result: SendAddonMessageResult
```
Flags: no secret args

#### C_ChatInfo.SendAddonMessageLogged
> Sends a text payload to other clients specified by chatChannel and target which are registered to listen for prefix. Intended for plain text payloads; logged and throttled.
```lua
C_ChatInfo.SendAddonMessageLogged(prefix: cstring, message: cstring, chatType: cstring?, target: cstring?) -> result: SendAddonMessageResult?
```
Flags: no secret args

#### C_ChatInfo.SendCautionaryChatMessage
```lua
C_ChatInfo.SendCautionaryChatMessage(confirmNumber: number)
```
Flags: secret args only when untainted

#### C_ChatInfo.SendChatMessage
```lua
C_ChatInfo.SendChatMessage(message: cstring, chatType: SendChatMessageType?, languageID: number?, target: cstring?)
```
Flags: restricted, secret args only when untainted

#### C_ChatInfo.SwapChatChannelsByChannelIndex
```lua
C_ChatInfo.SwapChatChannelsByChannelIndex(firstChannelIndex: luaIndex, secondChannelIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_ChatInfo.UncensorChatLine
```lua
C_ChatInfo.UncensorChatLine(chatLine: number)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ALTERNATIVE_DEFAULT_LANGUAGE_CHANGED` |  | ✅ | ✅ |  |
| `BN_CHAT_MSG_ADDON` | prefix, text, channel, senderID | ✅ | ✅ |  |
| `CAN_LOCAL_WHISPER_TARGET_RESPONSE` | whisperTarget, status | ✅ | ✅ | unique |
| `CAN_PLAYER_SPEAK_LANGUAGE_CHANGED` | languageId, canSpeakLanguage | ✅ | ✅ | unique |
| `CAUTIONARY_CHANNEL_MESSAGE` | confirmNumber | ✅ | ✅ |  |
| `CAUTIONARY_CHAT_MESSAGE` | chatLineID, confirmNumber | ✅ | ✅ |  |
| `CHANNEL_COUNT_UPDATE` | displayIndex, count | ✅ | ✅ |  |
| `CHANNEL_FLAGS_UPDATED` | displayIndex | ✅ | ✅ |  |
| `CHANNEL_INVITE_REQUEST` | channelID, name | ✅ | ✅ |  |
| `CHANNEL_LEFT` | chatChannelID, name | ✅ | ✅ |  |
| `CHANNEL_PASSWORD_REQUEST` | channelID | ✅ | ✅ |  |
| `CHANNEL_ROSTER_UPDATE` | displayIndex, count | ✅ | ✅ |  |
| `CHANNEL_UI_UPDATE` |  | ✅ | ✅ |  |
| `CHAT_COMBAT_MSG_ARENA_POINTS_GAIN` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_LOGGING_CHANGED` | whichLog, isEnabled | ✅ | ✅ |  |
| `CHAT_MSG_ACHIEVEMENT` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_MSG_ADDON` | prefix, text, channel, sender, target, zoneChannelID, localID, name, instanceID | ✅ | ✅ |  |
| `CHAT_MSG_ADDON_LOGGED` | prefix, text, channel, sender, target, zoneChannelID, localID, name, instanceID | ✅ | ✅ |  |
| `CHAT_MSG_AFK` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_BG_SYSTEM_ALLIANCE` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_MSG_BG_SYSTEM_HORDE` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_MSG_BG_SYSTEM_NEUTRAL` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_MSG_BN` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_BN_INLINE_TOAST_ALERT` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_BN_INLINE_TOAST_BROADCAST` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_BN_INLINE_TOAST_BROADCAST_INFORM` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_BN_INLINE_TOAST_CONVERSATION` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_BN_WHISPER` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_BN_WHISPER_INFORM` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_BN_WHISPER_PLAYER_OFFLINE` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_CHANNEL` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_CHANNEL_JOIN` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_CHANNEL_LEAVE` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_CHANNEL_LEAVE_PREVENTED` | channelName | ✅ | ✅ |  |
| `CHAT_MSG_CHANNEL_LIST` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_CHANNEL_NOTICE` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_CHANNEL_NOTICE_USER` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_COLLECTED_APPEARANCE` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_MSG_COMBAT_FACTION_CHANGE` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_MSG_COMBAT_HONOR_GAIN` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_MSG_COMBAT_MISC_INFO` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_MSG_COMBAT_XP_GAIN` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_MSG_COMMUNITIES_CHANNEL` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_CURRENCY` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_MSG_DND` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_EMOTE` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_FILTERED` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_MSG_GUILD` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_GUILD_ACHIEVEMENT` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_MSG_GUILD_DISCORD` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_MSG_GUILD_ITEM_LOOTED` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_MSG_IGNORED` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_INSTANCE_CHAT` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_INSTANCE_CHAT_LEADER` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_LOOT` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_MSG_MONEY` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_MSG_MONSTER_EMOTE` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_MONSTER_PARTY` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_MONSTER_SAY` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_MONSTER_WHISPER` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_MONSTER_YELL` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_OFFICER` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_OPENING` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_PARTY` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_PARTY_LEADER` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_PET_BATTLE_COMBAT_LOG` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_MSG_PET_BATTLE_INFO` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_MSG_PET_INFO` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_MSG_PING` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_RAID` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_RAID_BOSS_EMOTE` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_RAID_BOSS_WHISPER` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_RAID_LEADER` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_RAID_WARNING` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_RESTRICTED` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ |  |
| `CHAT_MSG_SAY` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_SKILL` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_SYSTEM` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_TARGETICONS` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_TEXT_EMOTE` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_TRADESKILLS` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_VOICE_TEXT` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_WHISPER` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_WHISPER_INFORM` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_MSG_YELL` | text, playerName, languageName (never secret), channelName (never secret), playerName2, specialFlags (never secret), zoneChannelID (never secret), channelIndex (never secret), channelBaseName (never secret), languageID (never secret), lineID (never secret), guid, bnSenderID, isMobile (never secret), isSubtitle (never secret), hideSenderInLetterbox (never secret), suppressRaidIcons (never secret), discordInfo | ✅ | ✅ | secret in chat lockdown |
| `CHAT_REGIONAL_SEND_FAILED` |  | ✅ | ✅ |  |
| `CHAT_REGIONAL_STATUS_CHANGED` | isServiceAvailable | ✅ | ✅ |  |
| `CHAT_SERVER_DISCONNECTED` | isInitialMessage | ✅ | ✅ |  |
| `CHAT_SERVER_RECONNECTED` |  | ✅ | ✅ |  |
| `CLEAR_BOSS_EMOTES` |  | ✅ | ✅ |  |
| `DAILY_RESET_INSTANCE_WELCOME` | mapname, timeLeft | ✅ | ✅ |  |
| `INSTANCE_RESET_WARNING` | warningMessage, timeLeft | ✅ | ✅ |  |
| `LANGUAGE_LIST_CHANGED` |  | ✅ | ✅ |  |
| `NOTIFY_CHAT_SUPPRESSED` |  | ✅ | ✅ |  |
| `QUEST_BOSS_EMOTE` | text, playerName, displayTime, enableBossEmoteWarningSound | ✅ | ✅ |  |
| `RAID_BOSS_EMOTE` | text, playerName, displayTime, enableBossEmoteWarningSound | ✅ | ✅ |  |
| `RAID_BOSS_WHISPER` | text, playerName, displayTime, enableBossEmoteWarningSound | ✅ | ✅ |  |
| `RAID_INSTANCE_WELCOME` | mapname, timeLeft, locked, extended | ✅ | ✅ |  |
| `UPDATE_CHAT_COLOR` | name, r, g, b | ✅ | ✅ |  |
| `UPDATE_CHAT_COLOR_NAME_BY_CLASS` | name, colorNameByClass | ✅ | ✅ |  |
| `UPDATE_CHAT_WINDOWS` |  | ✅ | ✅ |  |
| `UPDATE_FLOATING_CHAT_WINDOWS` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### ChatMessageEventParams (Structure)
| Field | Type | Notes |
|---|---|---|
| `text` | cstring |  |
| `playerName` | cstring |  |
| `languageName` | cstring |  |
| `channelName` | cstring |  |
| `playerName2` | cstring |  |
| `specialFlags` | cstring |  |
| `zoneChannelID` | number |  |
| `channelIndex` | number |  |
| `channelBaseName` | cstring |  |
| `languageID` | number |  |
| `lineID` | number |  |
| `guid` | WOWGUID |  |
| `bnSenderID` | number |  |
| `isMobile` | bool |  |
| `isSubtitle` | bool |  |
| `hideSenderInLetterbox` | bool |  |
| `suppressRaidIcons` | bool |  |
| `discordInfo` | DiscordChatInfo |  |

### SendChatMessageParams (Structure)
| Field | Type | Notes |
|---|---|---|
| `message` | cstring |  |
| `chatType` | SendChatMessageType? | Chat type string ('SAY', 'EMOTE', etc.). Defaults to 'SAY' if not specified. |
| `languageID` | number? | Language to send the message in. |
| `target` | cstring? | Name of the player to send a message to. Only applies to chat types that support targeted messages. |

