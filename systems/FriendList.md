# FriendList (`C_FriendList`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_FriendList.AddFriend(name, [notes])` |  | ✅ | ✅ | restricted |
| `C_FriendList.AddIgnore(name)` | added | ✅ | ✅ |  |
| `C_FriendList.AddOrDelIgnore(name)` |  | ✅ | ✅ |  |
| `C_FriendList.AddOrRemoveFriend(name, notes)` |  | ✅ | ✅ | restricted |
| `C_FriendList.DelIgnore(name)` | removed | ✅ | ✅ |  |
| `C_FriendList.DelIgnoreByIndex(index)` |  | ✅ | ✅ |  |
| `C_FriendList.GetFriendInfo(name)` | info | ✅ | ✅ |  |
| `C_FriendList.GetFriendInfoByIndex(index)` | info | ✅ | ✅ |  |
| `C_FriendList.GetIgnoreName(index)` | name | ✅ | ✅ |  |
| `C_FriendList.GetNumFriends()` | numFriends | ✅ | ✅ |  |
| `C_FriendList.GetNumIgnores()` | numIgnores | ✅ | ✅ |  |
| `C_FriendList.GetNumOnlineFriends()` | numOnline | ✅ | ✅ |  |
| `C_FriendList.GetNumWhoResults()` | numWhos, totalNumWhos | ✅ | ✅ |  |
| `C_FriendList.GetSelectedFriend()` | index | ✅ | ✅ |  |
| `C_FriendList.GetSelectedIgnore()` | index | ✅ | ✅ |  |
| `C_FriendList.GetWhoInfo(index)` | info | ✅ | ✅ |  |
| `C_FriendList.GetWhoRaceFilters()` | filters | ✅ | ✅ |  |
| `C_FriendList.IsFriend(guid)` | isFriend | ✅ | ✅ |  |
| `C_FriendList.IsIgnored(token)` | isIgnored | ✅ | ✅ |  |
| `C_FriendList.IsIgnoredByGuid(guid)` | isIgnored | ✅ | ✅ |  |
| `C_FriendList.IsLegacyFriendSystemEnabled()` | isLegacyFriendSystemEnabled | ✅ | ✅ |  |
| `C_FriendList.IsOnIgnoredList(token)` | isIgnored | ✅ | ✅ |  |
| `C_FriendList.RemoveFriend(name)` | removed | ✅ | ✅ |  |
| `C_FriendList.RemoveFriendByIndex(index)` |  | ✅ | ✅ |  |
| `C_FriendList.SendWho(filter, [origin], [filters])` |  | ✅ | ✅ | restricted |
| `C_FriendList.SetFriendNotes(name, notes)` | found | ✅ | ✅ |  |
| `C_FriendList.SetFriendNotesByIndex(index, notes)` |  | ✅ | ✅ |  |
| `C_FriendList.SetSelectedFriend(index)` |  | ✅ | ✅ |  |
| `C_FriendList.SetSelectedIgnore(index)` |  | ✅ | ✅ |  |
| `C_FriendList.SetWhoToUi(whoToUi)` |  | ✅ | ✅ |  |
| `C_FriendList.ShowFriends()` |  | ✅ | ✅ |  |
| `C_FriendList.SortWho(sorting, [ascending])` |  | ✅ | ✅ |  |

### Signatures

#### C_FriendList.AddFriend
```lua
C_FriendList.AddFriend(name: cstring, notes: cstring?)
```
Flags: restricted, secret args only when untainted

#### C_FriendList.AddIgnore
```lua
C_FriendList.AddIgnore(name: cstring) -> added: bool
```
Flags: secret args only when untainted

#### C_FriendList.AddOrDelIgnore
```lua
C_FriendList.AddOrDelIgnore(name: cstring)
```
Flags: secret args only when untainted

#### C_FriendList.AddOrRemoveFriend
```lua
C_FriendList.AddOrRemoveFriend(name: cstring, notes: cstring)
```
Flags: restricted, secret args only when untainted

#### C_FriendList.DelIgnore
```lua
C_FriendList.DelIgnore(name: cstring) -> removed: bool
```
Flags: secret args only when untainted

#### C_FriendList.DelIgnoreByIndex
```lua
C_FriendList.DelIgnoreByIndex(index: luaIndex)
```
Flags: secret args only when untainted

#### C_FriendList.GetFriendInfo
```lua
C_FriendList.GetFriendInfo(name: cstring) -> info: FriendInfo
```
Flags: secret args only when untainted

#### C_FriendList.GetFriendInfoByIndex
```lua
C_FriendList.GetFriendInfoByIndex(index: luaIndex) -> info: FriendInfo
```
Flags: secret args only when untainted

#### C_FriendList.GetIgnoreName
```lua
C_FriendList.GetIgnoreName(index: luaIndex) -> name: string?
```
Flags: secret args only when untainted

#### C_FriendList.GetNumFriends
```lua
C_FriendList.GetNumFriends() -> numFriends: number
```

#### C_FriendList.GetNumIgnores
```lua
C_FriendList.GetNumIgnores() -> numIgnores: number
```

#### C_FriendList.GetNumOnlineFriends
```lua
C_FriendList.GetNumOnlineFriends() -> numOnline: number
```

#### C_FriendList.GetNumWhoResults
```lua
C_FriendList.GetNumWhoResults() -> numWhos: number, totalNumWhos: number
```

#### C_FriendList.GetSelectedFriend
```lua
C_FriendList.GetSelectedFriend() -> index: luaIndex?
```

#### C_FriendList.GetSelectedIgnore
```lua
C_FriendList.GetSelectedIgnore() -> index: luaIndex?
```

#### C_FriendList.GetWhoInfo
```lua
C_FriendList.GetWhoInfo(index: luaIndex) -> info: WhoInfo
```
Flags: secret args only when untainted

#### C_FriendList.GetWhoRaceFilters
```lua
C_FriendList.GetWhoRaceFilters() -> filters: WhoFilter[]
```

#### C_FriendList.IsFriend
```lua
C_FriendList.IsFriend(guid: WOWGUID) -> isFriend: bool
```
Flags: secret args only when untainted

#### C_FriendList.IsIgnored
```lua
C_FriendList.IsIgnored(token: cstring) -> isIgnored: bool
```
Flags: secret args only when untainted

#### C_FriendList.IsIgnoredByGuid
```lua
C_FriendList.IsIgnoredByGuid(guid: WOWGUID) -> isIgnored: bool
```
Flags: secret args only when untainted

#### C_FriendList.IsLegacyFriendSystemEnabled
```lua
C_FriendList.IsLegacyFriendSystemEnabled() -> isLegacyFriendSystemEnabled: bool
```

#### C_FriendList.IsOnIgnoredList
```lua
C_FriendList.IsOnIgnoredList(token: cstring) -> isIgnored: bool
```
Flags: secret args only when untainted

#### C_FriendList.RemoveFriend
```lua
C_FriendList.RemoveFriend(name: cstring) -> removed: bool
```
Flags: secret args only when untainted

#### C_FriendList.RemoveFriendByIndex
```lua
C_FriendList.RemoveFriendByIndex(index: luaIndex)
```
Flags: secret args only when untainted

#### C_FriendList.SendWho
```lua
C_FriendList.SendWho(filter: cstring, origin: number?, filters: SendWhoFilters?)
```
Flags: restricted, secret args only when untainted

#### C_FriendList.SetFriendNotes
```lua
C_FriendList.SetFriendNotes(name: cstring, notes: cstring) -> found: bool
```
Flags: secret args only when untainted

#### C_FriendList.SetFriendNotesByIndex
```lua
C_FriendList.SetFriendNotesByIndex(index: luaIndex, notes: cstring)
```
Flags: secret args only when untainted

#### C_FriendList.SetSelectedFriend
```lua
C_FriendList.SetSelectedFriend(index: luaIndex)
```
Flags: secret args only when untainted

#### C_FriendList.SetSelectedIgnore
```lua
C_FriendList.SetSelectedIgnore(index: luaIndex)
```
Flags: secret args only when untainted

#### C_FriendList.SetWhoToUi
```lua
C_FriendList.SetWhoToUi(whoToUi: bool)
```
Flags: secret args only when untainted

#### C_FriendList.ShowFriends
```lua
C_FriendList.ShowFriends()
```

#### C_FriendList.SortWho
```lua
C_FriendList.SortWho(sorting: cstring, ascending: bool?)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `BATTLE_NET_FRIEND_TAG_ENABLED_STATUS_UPDATED` |  | ✅ | ✅ |  |
| `BATTLE_NET_TITLE_FRIEND_CUSTOM_NAME_ENABLED_STATUS_UPDATED` |  | ✅ | ✅ |  |
| `BN_BLOCK_FAILED_TOO_MANY` | blockType | ✅ | ✅ |  |
| `BN_BLOCK_LIST_UPDATED` |  | ✅ | ✅ |  |
| `BN_CHAT_WHISPER_UNDELIVERABLE` | senderID | ✅ | ✅ |  |
| `BN_CONNECTED` | suppressNotification | ✅ | ✅ |  |
| `BN_CUSTOM_MESSAGE_CHANGED` | id | ✅ | ✅ |  |
| `BN_CUSTOM_MESSAGE_LOADED` |  | ✅ | ✅ |  |
| `BN_DISCONNECTED` | result, suppressNotification | ✅ | ✅ |  |
| `BN_FRIEND_ACCOUNT_OFFLINE` | friendId, isCompanionApp | ✅ | ✅ |  |
| `BN_FRIEND_ACCOUNT_ONLINE` | friendId, isCompanionApp | ✅ | ✅ |  |
| `BN_FRIEND_INFO_CHANGED` | friendIndex | ✅ | ✅ |  |
| `BN_FRIEND_INVITE_ADDED` | accountID | ✅ | ✅ |  |
| `BN_FRIEND_INVITE_LIST_INITIALIZED` | listSize | ✅ | ✅ |  |
| `BN_FRIEND_INVITE_REMOVED` |  | ✅ | ✅ |  |
| `BN_FRIEND_LIST_SIZE_CHANGED` | accountID | ✅ | ✅ |  |
| `BN_INFO_CHANGED` |  | ✅ | ✅ |  |
| `BN_REQUEST_FOF_SUCCEEDED` |  | ✅ | ✅ |  |
| `CONFIRM_BATTLE_NET_FRIEND_INVITE_SHOW` | name, friendLevel | ✅ | ✅ |  |
| `FRIENDLIST_UPDATE` |  | ✅ | ✅ |  |
| `IGNORELIST_UPDATE` |  | ✅ | ✅ |  |
| `LEGACY_FRIEND_SYSTEM_STATUS_UPDATED` |  | ✅ | ✅ |  |
| `MUTELIST_UPDATE` |  | ✅ | ✅ |  |
| `NEW_MATCHMAKING_PARTY_INVITE` |  | ✅ | ✅ |  |
| `REJECTED_MATCHMAKING_PARTY_INVITE` | name | ✅ | ✅ |  |
| `SOCIAL_UI_FRIENDS_LIST_SYSTEM_STATUS_UPDATED` |  | ✅ | ✅ |  |
| `WHO_LIST_UPDATE` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### FriendInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `connected` | bool |  |
| `name` | string |  |
| `className` | string? |  |
| `area` | string? |  |
| `notes` | string? |  |
| `guid` | WOWGUID |  |
| `level` | number |  |
| `dnd` | bool |  |
| `afk` | bool |  |
| `rafLinkType` | RafLinkType |  |

### SendWhoFilters (Structure)
| Field | Type | Notes |
|---|---|---|
| `classIDs` | number[] |  |
| `raceIDs` | number[] |  |
| `uiMapIDs` | number[] |  |

### WhoFilter (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `ID` | number |  |

### WhoInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `fullName` | string |  |
| `fullGuildName` | string |  |
| `level` | number |  |
| `raceStr` | string |  |
| `classStr` | string |  |
| `area` | string |  |
| `filename` | string? |  |
| `gender` | number |  |
| `timerunningSeasonID` | number? |  |

