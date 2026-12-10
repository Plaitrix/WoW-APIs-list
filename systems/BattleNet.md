# BattleNet (`C_BattleNet`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_BattleNet.AreFriendTagsEnabled()` | areFriendTagsEnabled | ✅ | ✅ |  |
| `C_BattleNet.AreHighResTexturesInstalled()` | installed | ✅ | ✅ |  |
| `C_BattleNet.AreRealIDFriendsEnabled()` | areRealIDFriendsEnabled | ✅ | ✅ |  |
| `C_BattleNet.AreTitleFriendCustomNamesEnabled()` | areTitleFriendCustomNamesEnabled | ✅ | ✅ |  |
| `C_BattleNet.AreTitleFriendsEnabled()` | areTitleFriendsEnabled | ✅ | ✅ |  |
| `C_BattleNet.BNCheckBattleTagInviteToRecentAlly(recentAllyGUID)` |  | ✅ | ✅ |  |
| `C_BattleNet.BNCheckTitleFriendInviteToUnit(unit)` |  | ✅ | ✅ |  |
| `C_BattleNet.CanToggleHighResTexturesWithoutClientReload()` | canToggle | ✅ | ✅ |  |
| `C_BattleNet.GetAccountInfoByGUID(guid)` | accountInfo | ✅ | ✅ |  |
| `C_BattleNet.GetAccountInfoByID(id, [wowAccountGUID])` | accountInfo | ✅ | ✅ |  |
| `C_BattleNet.GetCustomTitleFriendName(id)` | customName | ✅ | ✅ |  |
| `C_BattleNet.GetDefaultTitleWhisperTarget(id)` | whisperTarget | ✅ | ✅ |  |
| `C_BattleNet.GetFriendAccountInfo(friendIndex, [wowAccountGUID])` | accountInfo | ✅ | ✅ |  |
| `C_BattleNet.GetFriendGameAccountInfo(friendIndex, accountIndex)` | gameAccountInfo | ✅ | ✅ |  |
| `C_BattleNet.GetFriendInviteInfo(inviteIndex)` | inviteInfo | ✅ | ✅ |  |
| `C_BattleNet.GetFriendLevelFromInviteText(inviteText)` | friendLevel | ✅ | ✅ |  |
| `C_BattleNet.GetFriendNumGameAccounts(friendIndex)` | numGameAccounts | ✅ | ✅ |  |
| `C_BattleNet.GetGameAccountInfoByGUID(guid)` | gameAccountInfo | ✅ | ✅ |  |
| `C_BattleNet.GetGameAccountInfoByID(id)` | gameAccountInfo | ✅ | ✅ |  |
| `C_BattleNet.InstallHighResTextures()` |  | ✅ | ✅ | restricted |
| `C_BattleNet.InviteFriend(gameAccountID)` |  | ✅ | ✅ |  |
| `C_BattleNet.IsBattleNetFriendsListEnabled()` | isBattleNetFriendsListEnabled | ✅ | ✅ |  |
| `C_BattleNet.IsBattleNetFriendsListSupported()` | isBattleNetFriendsListSupported | ✅ | ✅ |  |
| `C_BattleNet.IsFriendTagSupportedForCurrentGameType(friendTag)` | isFriendTagSupportedForCurrentGameType | ✅ | ✅ |  |
| `C_BattleNet.IsGameAccountOnSameRealm(id)` | isOnSameRealm | ✅ | ✅ |  |
| `C_BattleNet.SearchFriends(searchInfo)` | friendsData | ✅ | ✅ | restricted |
| `C_BattleNet.SendGameData(gameAccountID, prefix, data)` | result | ✅ | ✅ |  |
| `C_BattleNet.SendTitleFriendInviteByName(name)` |  | ✅ | ✅ | restricted |
| `C_BattleNet.SendVerifiedBattleNetFriendInvite()` |  | ✅ | ✅ |  |
| `C_BattleNet.SendWhisper(bnetAccountID, text)` | success | ✅ | ✅ | restricted |
| `C_BattleNet.SetAFK(isAFK)` |  | ✅ | ✅ | restricted |
| `C_BattleNet.SetAppearOffline(isAppearOffline)` |  | ✅ | ✅ | restricted |
| `C_BattleNet.SetBlocked(bnetAccountID, block)` |  | ✅ | ✅ | restricted |
| `C_BattleNet.SetCustomMessage(text)` | success | ✅ | ✅ | restricted |
| `C_BattleNet.SetCustomTitleFriendName(id, customName)` |  | ✅ | ✅ |  |
| `C_BattleNet.SetDND(isDND)` |  | ✅ | ✅ | restricted |
| `C_BattleNet.SetFriendTags(id, friendTags)` |  | ✅ | ✅ |  |

### Signatures

#### C_BattleNet.AreFriendTagsEnabled
```lua
C_BattleNet.AreFriendTagsEnabled() -> areFriendTagsEnabled: bool
```

#### C_BattleNet.AreHighResTexturesInstalled
```lua
C_BattleNet.AreHighResTexturesInstalled() -> installed: bool
```

#### C_BattleNet.AreRealIDFriendsEnabled
```lua
C_BattleNet.AreRealIDFriendsEnabled() -> areRealIDFriendsEnabled: bool
```

#### C_BattleNet.AreTitleFriendCustomNamesEnabled
```lua
C_BattleNet.AreTitleFriendCustomNamesEnabled() -> areTitleFriendCustomNamesEnabled: bool
```

#### C_BattleNet.AreTitleFriendsEnabled
```lua
C_BattleNet.AreTitleFriendsEnabled() -> areTitleFriendsEnabled: bool
```

#### C_BattleNet.BNCheckBattleTagInviteToRecentAlly
```lua
C_BattleNet.BNCheckBattleTagInviteToRecentAlly(recentAllyGUID: WOWGUID)
```
Flags: secret args only when untainted

#### C_BattleNet.BNCheckTitleFriendInviteToUnit
```lua
C_BattleNet.BNCheckTitleFriendInviteToUnit(unit: UnitToken)
```
Flags: secret args only when untainted

#### C_BattleNet.CanToggleHighResTexturesWithoutClientReload
```lua
C_BattleNet.CanToggleHighResTexturesWithoutClientReload() -> canToggle: bool
```

#### C_BattleNet.GetAccountInfoByGUID
```lua
C_BattleNet.GetAccountInfoByGUID(guid: WOWGUID) -> accountInfo: BNetAccountInfo?
```
Flags: secret args only when untainted

#### C_BattleNet.GetAccountInfoByID
```lua
C_BattleNet.GetAccountInfoByID(id: number, wowAccountGUID: WOWGUID?) -> accountInfo: BNetAccountInfo?
```
Flags: secret args only when untainted

#### C_BattleNet.GetCustomTitleFriendName
```lua
C_BattleNet.GetCustomTitleFriendName(id: number) -> customName: string
```
Flags: secret args only when untainted

#### C_BattleNet.GetDefaultTitleWhisperTarget
```lua
C_BattleNet.GetDefaultTitleWhisperTarget(id: number) -> whisperTarget: string
```
Flags: secret args only when untainted

#### C_BattleNet.GetFriendAccountInfo
```lua
C_BattleNet.GetFriendAccountInfo(friendIndex: luaIndex, wowAccountGUID: WOWGUID?) -> accountInfo: BNetAccountInfo?
```
Flags: secret args only when untainted

#### C_BattleNet.GetFriendGameAccountInfo
```lua
C_BattleNet.GetFriendGameAccountInfo(friendIndex: luaIndex, accountIndex: luaIndex) -> gameAccountInfo: BNetGameAccountInfo?
```
Flags: secret args only when untainted

#### C_BattleNet.GetFriendInviteInfo
```lua
C_BattleNet.GetFriendInviteInfo(inviteIndex: luaIndex) -> inviteInfo: BNetFriendInviteInfo?
```
Flags: secret args only when untainted

#### C_BattleNet.GetFriendLevelFromInviteText
```lua
C_BattleNet.GetFriendLevelFromInviteText(inviteText: cstring) -> friendLevel: BattleNetFriendLevel
```
Flags: secret args only when untainted

#### C_BattleNet.GetFriendNumGameAccounts
```lua
C_BattleNet.GetFriendNumGameAccounts(friendIndex: luaIndex) -> numGameAccounts: number
```
Flags: secret args only when untainted

#### C_BattleNet.GetGameAccountInfoByGUID
```lua
C_BattleNet.GetGameAccountInfoByGUID(guid: WOWGUID) -> gameAccountInfo: BNetGameAccountInfo?
```
Flags: secret args only when untainted

#### C_BattleNet.GetGameAccountInfoByID
```lua
C_BattleNet.GetGameAccountInfoByID(id: number) -> gameAccountInfo: BNetGameAccountInfo?
```
Flags: secret args only when untainted

#### C_BattleNet.InstallHighResTextures
```lua
C_BattleNet.InstallHighResTextures()
```
Flags: restricted

#### C_BattleNet.InviteFriend
```lua
C_BattleNet.InviteFriend(gameAccountID: number)
```
Flags: secret args only when untainted

#### C_BattleNet.IsBattleNetFriendsListEnabled
```lua
C_BattleNet.IsBattleNetFriendsListEnabled() -> isBattleNetFriendsListEnabled: bool
```

#### C_BattleNet.IsBattleNetFriendsListSupported
```lua
C_BattleNet.IsBattleNetFriendsListSupported() -> isBattleNetFriendsListSupported: bool
```

#### C_BattleNet.IsFriendTagSupportedForCurrentGameType
```lua
C_BattleNet.IsFriendTagSupportedForCurrentGameType(friendTag: BattleNetFriendTag) -> isFriendTagSupportedForCurrentGameType: bool
```
Flags: secret args only when untainted

#### C_BattleNet.IsGameAccountOnSameRealm
```lua
C_BattleNet.IsGameAccountOnSameRealm(id: number) -> isOnSameRealm: bool
```
Flags: secret args only when untainted

#### C_BattleNet.SearchFriends
```lua
C_BattleNet.SearchFriends(searchInfo: AuroraFriendsSearchInfo) -> friendsData: luaIndex[]
```
Flags: restricted, secret args only when untainted

#### C_BattleNet.SendGameData
```lua
C_BattleNet.SendGameData(gameAccountID: number, prefix: stringView, data: stringView) -> result: SendAddonMessageResult
```
Flags: secret args only when untainted

#### C_BattleNet.SendTitleFriendInviteByName
```lua
C_BattleNet.SendTitleFriendInviteByName(name: cstring)
```
Flags: restricted, secret args only when untainted

#### C_BattleNet.SendVerifiedBattleNetFriendInvite
```lua
C_BattleNet.SendVerifiedBattleNetFriendInvite()
```

#### C_BattleNet.SendWhisper
```lua
C_BattleNet.SendWhisper(bnetAccountID: number, text: stringView) -> success: bool
```
Flags: restricted, secret args only when untainted

#### C_BattleNet.SetAFK
```lua
C_BattleNet.SetAFK(isAFK: bool)
```
Flags: restricted, secret args only when untainted

#### C_BattleNet.SetAppearOffline
```lua
C_BattleNet.SetAppearOffline(isAppearOffline: bool)
```
Flags: restricted, secret args only when untainted

#### C_BattleNet.SetBlocked
```lua
C_BattleNet.SetBlocked(bnetAccountID: number, block: bool)
```
Flags: restricted, secret args only when untainted

#### C_BattleNet.SetCustomMessage
```lua
C_BattleNet.SetCustomMessage(text: cstring) -> success: bool
```
Flags: restricted, secret args only when untainted

#### C_BattleNet.SetCustomTitleFriendName
```lua
C_BattleNet.SetCustomTitleFriendName(id: number, customName: cstring)
```
Flags: secret args only when untainted

#### C_BattleNet.SetDND
```lua
C_BattleNet.SetDND(isDND: bool)
```
Flags: restricted, secret args only when untainted

#### C_BattleNet.SetFriendTags
```lua
C_BattleNet.SetFriendTags(id: number, friendTags: BattleNetFriendTag[])
```
Flags: secret args only when untainted

## Tables (enums and structures)

### AuroraFriendsSearchInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `searchText` | string |  |
| `isOnline` | bool |  |
| `isOffline` | bool |  |
| `isDND` | bool |  |
| `isAFK` | bool |  |
| `isInQueue` | bool |  |
| `isAvailableForQueue` | bool |  |
| `tags` | BattleNetFriendTag[] |  |

### BNetAccountInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `bnetAccountID` | number |  |
| `accountName` | string |  |
| `battleTag` | string |  |
| `isFriend` | bool |  |
| `isBattleTagFriend` | bool |  |
| `friendLevel` | BattleNetFriendLevel? |  |
| `lastOnlineTime` | number |  |
| `isAFK` | bool |  |
| `isDND` | bool |  |
| `isFavorite` | bool |  |
| `friendTags` | BattleNetFriendTag[] |  |
| `appearOffline` | bool |  |
| `customMessage` | string |  |
| `customMessageTime` | number |  |
| `note` | string |  |
| `rafLinkType` | RafLinkType |  |
| `gameAccountInfo` | BNetGameAccountInfo |  |

### BNetFriendInviteInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `inviteID` | number |  |
| `accountName` | kstringAuroraName |  |
| `creationTimestamp` | number |  |
| `friendLevel` | BattleNetFriendLevel? |  |

### BNetGameAccountInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `gameAccountID` | number |  |
| `clientProgram` | string |  |
| `isOnline` | bool |  |
| `isGameBusy` | bool |  |
| `isGameAFK` | bool |  |
| `isAppearOffline` | bool |  |
| `wowProjectID` | number? |  |
| `characterName` | string? |  |
| `realmName` | string? |  |
| `realmDisplayName` | string? |  |
| `realmID` | number? |  |
| `hasRealmInfo` | bool |  |
| `factionName` | string? |  |
| `raceName` | string? |  |
| `classID` | number? |  |
| `className` | string? |  |
| `classFilename` | cstring? |  |
| `areaName` | string? |  |
| `characterLevel` | number? |  |
| `richPresence` | string? |  |
| `playerGuid` | WOWGUID? |  |
| `canSummon` | bool |  |
| `hasFocus` | bool |  |
| `regionID` | number |  |
| `isInCurrentRegion` | bool |  |
| `timerunningSeasonID` | number? |  |
| `subIcon` | string? |  |

