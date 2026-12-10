# Discord (`C_Discord`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Discord.Authorize()` |  | ✅ | ✅ | restricted |
| `C_Discord.GetDiscordChannelName(serverIndex, channelIndex)` | name | ✅ | ✅ | restricted |
| `C_Discord.GetDiscordUserID()` | userID | ✅ | ✅ | restricted |
| `C_Discord.GetDiscordUserName(userID)` | userName | ✅ | ✅ | restricted |
| `C_Discord.GetDisplayNameType()` | type | ✅ | ✅ | restricted |
| `C_Discord.GetGuildLinkStatus()` | isFullyLinked, linkedChannelName, linkedServerName | ✅ | ✅ | restricted |
| `C_Discord.GetNumDiscordChannels(serverIndex)` | count, valid | ✅ | ✅ | restricted |
| `C_Discord.GetNumDiscordServers()` | count | ✅ | ✅ | restricted |
| `C_Discord.GetServerLinkableChannels(index)` |  | ✅ | ✅ | restricted |
| `C_Discord.GetServerName(index)` | name | ✅ | ✅ | restricted |
| `C_Discord.GuildLink(serverIndex, channelIndex)` |  | ✅ | ✅ | restricted |
| `C_Discord.GuildUnlink()` |  | ✅ | ✅ | restricted |
| `C_Discord.IsEnabled()` | enabled | ✅ | ✅ |  |
| `C_Discord.IsGuildChannelLinked()` | isLinked | ✅ | ✅ | restricted |
| `C_Discord.IsGuildSettingSet(setting)` | isSet | ✅ | ✅ | restricted |
| `C_Discord.IsUserOAuthed()` | hasOAuth | ✅ | ✅ | restricted |
| `C_Discord.IsVoiceEnabled()` | enabled | ✅ | ✅ |  |
| `C_Discord.RefreshAuth()` |  | ✅ | ✅ | restricted |
| `C_Discord.SetGuildSetting(setting, set)` |  | ✅ | ✅ | restricted |
| `C_Discord.UpdateDiscordServers()` |  | ✅ | ✅ | restricted |
| `C_Discord.UpdateGuildLobby()` |  | ✅ | ✅ | restricted |

### Signatures

#### C_Discord.Authorize
```lua
C_Discord.Authorize()
```
Flags: restricted

#### C_Discord.GetDiscordChannelName
```lua
C_Discord.GetDiscordChannelName(serverIndex: luaIndex, channelIndex: luaIndex) -> name: string
```
Flags: restricted, secret args only when untainted

#### C_Discord.GetDiscordUserID
```lua
C_Discord.GetDiscordUserID() -> userID: DiscordMemberOpaqueID
```
Flags: restricted

#### C_Discord.GetDiscordUserName
```lua
C_Discord.GetDiscordUserName(userID: DiscordMemberOpaqueID) -> userName: KStringDiscordUserName
```
Flags: restricted, secret args only when untainted

#### C_Discord.GetDisplayNameType
```lua
C_Discord.GetDisplayNameType() -> type: DiscordDisplayNameType
```
Flags: restricted

#### C_Discord.GetGuildLinkStatus
```lua
C_Discord.GetGuildLinkStatus() -> isFullyLinked: bool, linkedChannelName: string, linkedServerName: string
```
Flags: restricted

#### C_Discord.GetNumDiscordChannels
```lua
C_Discord.GetNumDiscordChannels(serverIndex: luaIndex) -> count: number, valid: bool
```
Flags: restricted, secret args only when untainted

#### C_Discord.GetNumDiscordServers
```lua
C_Discord.GetNumDiscordServers() -> count: number
```
Flags: restricted

#### C_Discord.GetServerLinkableChannels
```lua
C_Discord.GetServerLinkableChannels(index: luaIndex)
```
Flags: restricted, secret args only when untainted

#### C_Discord.GetServerName
```lua
C_Discord.GetServerName(index: luaIndex) -> name: string
```
Flags: restricted, secret args only when untainted

#### C_Discord.GuildLink
```lua
C_Discord.GuildLink(serverIndex: luaIndex, channelIndex: luaIndex)
```
Flags: restricted, secret args only when untainted

#### C_Discord.GuildUnlink
```lua
C_Discord.GuildUnlink()
```
Flags: restricted

#### C_Discord.IsEnabled
```lua
C_Discord.IsEnabled() -> enabled: bool
```

#### C_Discord.IsGuildChannelLinked
```lua
C_Discord.IsGuildChannelLinked() -> isLinked: bool
```
Flags: restricted

#### C_Discord.IsGuildSettingSet
```lua
C_Discord.IsGuildSettingSet(setting: DiscordGuildSettings) -> isSet: bool
```
Flags: restricted, secret args only when untainted

#### C_Discord.IsUserOAuthed
```lua
C_Discord.IsUserOAuthed() -> hasOAuth: bool
```
Flags: restricted

#### C_Discord.IsVoiceEnabled
```lua
C_Discord.IsVoiceEnabled() -> enabled: bool
```

#### C_Discord.RefreshAuth
```lua
C_Discord.RefreshAuth()
```
Flags: restricted

#### C_Discord.SetGuildSetting
```lua
C_Discord.SetGuildSetting(setting: DiscordGuildSettings, set: bool)
```
Flags: restricted, secret args only when untainted

#### C_Discord.UpdateDiscordServers
```lua
C_Discord.UpdateDiscordServers()
```
Flags: restricted

#### C_Discord.UpdateGuildLobby
```lua
C_Discord.UpdateGuildLobby()
```
Flags: restricted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `DISCORD_GUILD_ACHIEVEMENT` | achievementID | ✅ | ✅ |  |
| `DISCORD_GUILD_LOBBY_UPDATE` |  | ✅ | ✅ |  |
| `DISCORD_GUILD_SETTINGS_UPDATE` |  | ✅ | ✅ |  |
| `DISCORD_LINK_UPDATE` |  | ✅ | ✅ |  |
| `DISCORD_SERVER_LIST_UPDATE` |  | ✅ | ✅ |  |
| `DISCORD_STATUS_UPDATE` |  | ✅ | ✅ |  |

