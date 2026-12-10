# GuildInfo (`C_GuildInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_GuildInfo.AreGuildEventsEnabled()` | enabled | ✅ | ✅ |  |
| `C_GuildInfo.CanEditOfficerNote()` | canEditOfficerNote | ✅ | ✅ |  |
| `C_GuildInfo.CanSpeakInGuildChat()` | canSpeakInGuildChat | ✅ | ✅ |  |
| `C_GuildInfo.CanViewOfficerNote()` | canViewOfficerNote | ✅ | ✅ |  |
| `C_GuildInfo.Demote(name)` |  | ✅ | ✅ |  |
| `C_GuildInfo.Disband()` |  | ✅ | ✅ |  |
| `C_GuildInfo.GetGuildNewsInfo(index)` | newsInfo | ✅ | ✅ |  |
| `C_GuildInfo.GetGuildRankOrder(guid)` | rankOrder | ✅ | ✅ |  |
| `C_GuildInfo.GetGuildTabardInfo([unit])` | tabardInfo | ✅ | ✅ |  |
| `C_GuildInfo.GetInfoText()` | infoText | ✅ | ✅ | restricted |
| `C_GuildInfo.GetMOTD()` | motd | ✅ | ✅ | restricted |
| `C_GuildInfo.GetPreferredPlaySettings()` | loaded, preferredLocaleID, preferredDatacenterLocalityID, lastPreferredLocaleChangeDate, lastPreferredDatacenterLocalityChangeDate, changeCooldownDays | ✅ | ✅ |  |
| `C_GuildInfo.GetPreferredPlaySettingsFeatures()` | canChangeLocale, canChangeDatacenterLocality | ✅ | ✅ |  |
| `C_GuildInfo.GuildControlGetRankFlags(rankOrder)` | permissions | ✅ | ✅ |  |
| `C_GuildInfo.GuildRoster()` |  | ✅ | ✅ |  |
| `C_GuildInfo.Invite(name)` |  | ✅ | ✅ |  |
| `C_GuildInfo.IsDiscordStreamSeparate()` | separateStream | ✅ | ✅ |  |
| `C_GuildInfo.IsEncounterGuildNewsEnabled()` | enabled | ✅ | ✅ |  |
| `C_GuildInfo.IsGuildOfficer()` | isOfficer | ✅ | ✅ |  |
| `C_GuildInfo.IsGuildRankAssignmentAllowed(guid, rankOrder)` | isGuildRankAssignmentAllowed | ✅ | ✅ |  |
| `C_GuildInfo.IsGuildReputationEnabled()` | enabled | ✅ | ✅ |  |
| `C_GuildInfo.Leave()` |  | ✅ | ✅ |  |
| `C_GuildInfo.MemberExistsByName(name)` | exists | ✅ | ✅ |  |
| `C_GuildInfo.Promote(name)` |  | ✅ | ✅ |  |
| `C_GuildInfo.QueryGuildMemberRecipes(guildMemberGUID, skillLineID)` |  | ✅ | ✅ |  |
| `C_GuildInfo.QueryGuildMembersForRecipe(skillLineID, recipeSpellID, [recipeLevel])` | updatedRecipeSpellID | ✅ | ✅ |  |
| `C_GuildInfo.RemoveFromGuild(guid)` |  | ✅ | ✅ | restricted |
| `C_GuildInfo.RequestGuildRename(desiredName)` |  | ✅ | ✅ | restricted |
| `C_GuildInfo.RequestGuildRenameRefund()` |  | ✅ | ✅ | restricted |
| `C_GuildInfo.RequestPreferredPlaySettings()` | startedSuccessfully | ✅ | ✅ |  |
| `C_GuildInfo.RequestRenameNameCheck(desiredName)` |  | ✅ | ✅ |  |
| `C_GuildInfo.RequestRenameStatus()` | ableToRequest | ✅ | ✅ |  |
| `C_GuildInfo.SetGuildRankOrder(guid, rankOrder)` |  | ✅ | ✅ | restricted |
| `C_GuildInfo.SetInfoText(infoText)` |  | ✅ | ✅ | restricted |
| `C_GuildInfo.SetLeader(name)` |  | ✅ | ✅ |  |
| `C_GuildInfo.SetMOTD(motd)` |  | ✅ | ✅ | restricted |
| `C_GuildInfo.SetNote(guid, note, isPublic)` |  | ✅ | ✅ | restricted |
| `C_GuildInfo.SetPreferredPlaySettings(preferredLocaleID, preferredDatacenterLocalityID)` | startedSuccessfully | ✅ | ✅ |  |
| `C_GuildInfo.Uninvite(name)` |  | ✅ | ✅ |  |

### Signatures

#### C_GuildInfo.AreGuildEventsEnabled
```lua
C_GuildInfo.AreGuildEventsEnabled() -> enabled: bool
```

#### C_GuildInfo.CanEditOfficerNote
```lua
C_GuildInfo.CanEditOfficerNote() -> canEditOfficerNote: bool
```

#### C_GuildInfo.CanSpeakInGuildChat
```lua
C_GuildInfo.CanSpeakInGuildChat() -> canSpeakInGuildChat: bool
```

#### C_GuildInfo.CanViewOfficerNote
```lua
C_GuildInfo.CanViewOfficerNote() -> canViewOfficerNote: bool
```

#### C_GuildInfo.Demote
```lua
C_GuildInfo.Demote(name: cstring)
```
Flags: secret args only when untainted

#### C_GuildInfo.Disband
```lua
C_GuildInfo.Disband()
```

#### C_GuildInfo.GetGuildNewsInfo
```lua
C_GuildInfo.GetGuildNewsInfo(index: luaIndex) -> newsInfo: GuildNewsInfo
```
Flags: secret args only when untainted

#### C_GuildInfo.GetGuildRankOrder
```lua
C_GuildInfo.GetGuildRankOrder(guid: WOWGUID) -> rankOrder: luaIndex
```
Flags: secret args only when untainted

#### C_GuildInfo.GetGuildTabardInfo
```lua
C_GuildInfo.GetGuildTabardInfo(unit: UnitToken?) -> tabardInfo: GuildTabardInfo?
```
Flags: secret args only when untainted

#### C_GuildInfo.GetInfoText
```lua
C_GuildInfo.GetInfoText() -> infoText: string
```
Flags: restricted

#### C_GuildInfo.GetMOTD
```lua
C_GuildInfo.GetMOTD() -> motd: string
```
Flags: restricted

#### C_GuildInfo.GetPreferredPlaySettings
```lua
C_GuildInfo.GetPreferredPlaySettings() -> loaded: bool, preferredLocaleID: number, preferredDatacenterLocalityID: number, lastPreferredLocaleChangeDate: time_t, lastPreferredDatacenterLocalityChangeDate: time_t, changeCooldownDays: number
```

#### C_GuildInfo.GetPreferredPlaySettingsFeatures
```lua
C_GuildInfo.GetPreferredPlaySettingsFeatures() -> canChangeLocale: bool, canChangeDatacenterLocality: bool
```

#### C_GuildInfo.GuildControlGetRankFlags
```lua
C_GuildInfo.GuildControlGetRankFlags(rankOrder: luaIndex) -> permissions: bool[]
```
Flags: secret args only when untainted

#### C_GuildInfo.GuildRoster
```lua
C_GuildInfo.GuildRoster()
```

#### C_GuildInfo.Invite
```lua
C_GuildInfo.Invite(name: cstring)
```
Flags: secret args only when untainted

#### C_GuildInfo.IsDiscordStreamSeparate
```lua
C_GuildInfo.IsDiscordStreamSeparate() -> separateStream: bool
```

#### C_GuildInfo.IsEncounterGuildNewsEnabled
```lua
C_GuildInfo.IsEncounterGuildNewsEnabled() -> enabled: bool
```

#### C_GuildInfo.IsGuildOfficer
```lua
C_GuildInfo.IsGuildOfficer() -> isOfficer: bool
```

#### C_GuildInfo.IsGuildRankAssignmentAllowed
```lua
C_GuildInfo.IsGuildRankAssignmentAllowed(guid: WOWGUID, rankOrder: luaIndex) -> isGuildRankAssignmentAllowed: bool
```
Flags: secret args only when untainted

#### C_GuildInfo.IsGuildReputationEnabled
```lua
C_GuildInfo.IsGuildReputationEnabled() -> enabled: bool
```

#### C_GuildInfo.Leave
```lua
C_GuildInfo.Leave()
```

#### C_GuildInfo.MemberExistsByName
```lua
C_GuildInfo.MemberExistsByName(name: cstring) -> exists: bool
```
Flags: secret args only when untainted

#### C_GuildInfo.Promote
```lua
C_GuildInfo.Promote(name: cstring)
```
Flags: secret args only when untainted

#### C_GuildInfo.QueryGuildMemberRecipes
```lua
C_GuildInfo.QueryGuildMemberRecipes(guildMemberGUID: WOWGUID, skillLineID: number)
```
Flags: secret args only when untainted

#### C_GuildInfo.QueryGuildMembersForRecipe
```lua
C_GuildInfo.QueryGuildMembersForRecipe(skillLineID: number, recipeSpellID: number, recipeLevel: luaIndex?) -> updatedRecipeSpellID: number
```
Flags: secret args only when untainted

#### C_GuildInfo.RemoveFromGuild
```lua
C_GuildInfo.RemoveFromGuild(guid: WOWGUID)
```
Flags: restricted, secret args only when untainted

#### C_GuildInfo.RequestGuildRename
```lua
C_GuildInfo.RequestGuildRename(desiredName: cstring)
```
Flags: restricted, secret args only when untainted

#### C_GuildInfo.RequestGuildRenameRefund
```lua
C_GuildInfo.RequestGuildRenameRefund()
```
Flags: restricted

#### C_GuildInfo.RequestPreferredPlaySettings
```lua
C_GuildInfo.RequestPreferredPlaySettings() -> startedSuccessfully: bool
```

#### C_GuildInfo.RequestRenameNameCheck
```lua
C_GuildInfo.RequestRenameNameCheck(desiredName: cstring)
```
Flags: secret args only when untainted

#### C_GuildInfo.RequestRenameStatus
```lua
C_GuildInfo.RequestRenameStatus() -> ableToRequest: bool
```

#### C_GuildInfo.SetGuildRankOrder
```lua
C_GuildInfo.SetGuildRankOrder(guid: WOWGUID, rankOrder: luaIndex)
```
Flags: restricted, secret args only when untainted

#### C_GuildInfo.SetInfoText
```lua
C_GuildInfo.SetInfoText(infoText: cstring)
```
Flags: restricted, secret args only when untainted

#### C_GuildInfo.SetLeader
```lua
C_GuildInfo.SetLeader(name: cstring)
```
Flags: secret args only when untainted

#### C_GuildInfo.SetMOTD
```lua
C_GuildInfo.SetMOTD(motd: cstring)
```
Flags: restricted, secret args only when untainted

#### C_GuildInfo.SetNote
```lua
C_GuildInfo.SetNote(guid: WOWGUID, note: cstring, isPublic: bool)
```
Flags: restricted, secret args only when untainted

#### C_GuildInfo.SetPreferredPlaySettings
```lua
C_GuildInfo.SetPreferredPlaySettings(preferredLocaleID: number, preferredDatacenterLocalityID: number) -> startedSuccessfully: bool
```
Flags: secret args only when untainted

#### C_GuildInfo.Uninvite
```lua
C_GuildInfo.Uninvite(name: cstring)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `CLOSE_TABARD_FRAME` |  | ✅ | ✅ |  |
| `DISABLE_DECLINE_GUILD_INVITE` |  | ✅ | ✅ |  |
| `ENABLE_DECLINE_GUILD_INVITE` |  | ✅ | ✅ |  |
| `GUILDTABARD_UPDATE` |  | ✅ | ✅ |  |
| `GUILD_CHALLENGE_COMPLETED` | challengeType, currentCount, maxCount, goldAwarded | ✅ | ✅ |  |
| `GUILD_CHALLENGE_UPDATED` |  | ✅ | ✅ |  |
| `GUILD_EVENT_LOG_UPDATE` |  | ✅ | ✅ |  |
| `GUILD_INVITE_CANCEL` |  | ✅ | ✅ |  |
| `GUILD_INVITE_REQUEST` | inviter, guildName, guildAchievementPoints, oldGuildName, isNewGuild, tabardInfo | ✅ | ✅ |  |
| `GUILD_MOTD` | motdText | ✅ | ✅ | secret in chat lockdown |
| `GUILD_NEWS_UPDATE` |  | ✅ | ✅ | unique |
| `GUILD_PARTY_STATE_UPDATED` | inGuildParty | ✅ | ✅ |  |
| `GUILD_PREFERRED_PLAY_SETTINGS_UPDATED` | status, preferredLocaleID, preferredDatacenterLocalityID, lastPreferredLocaleChangeDate, lastPreferredDatacenterLocalityChangeDate | ✅ | ✅ |  |
| `GUILD_RANKS_UPDATE` |  | ✅ | ✅ |  |
| `GUILD_RANKS_UPDATE_ACTIVE_PLAYER` |  | ✅ | ✅ |  |
| `GUILD_RECIPE_KNOWN_BY_MEMBERS` |  | ✅ | ✅ |  |
| `GUILD_REGISTRAR_CLOSED` |  | ✅ | ✅ |  |
| `GUILD_REGISTRAR_SHOW` |  | ✅ | ✅ |  |
| `GUILD_RENAME_NAME_CHECK` | desiredName, status, nameErrorToken | ✅ | ✅ |  |
| `GUILD_RENAME_REFUND_RESULT` | guildName, status | ✅ | ✅ |  |
| `GUILD_RENAME_REQUIRED` | flagSet | ✅ | ✅ |  |
| `GUILD_RENAME_STATUS_UPDATE` | status | ✅ | ✅ |  |
| `GUILD_REWARDS_LIST` |  | ✅ | ✅ |  |
| `GUILD_REWARDS_LIST_UPDATE` |  | ✅ | ✅ | unique |
| `GUILD_ROSTER_UPDATE` | canRequestRosterUpdate | ✅ | ✅ |  |
| `GUILD_TRADESKILL_UPDATE` |  | ✅ | ✅ |  |
| `OPEN_TABARD_FRAME` |  | ✅ | ✅ |  |
| `PLAYER_GUILD_UPDATE` | unitTarget | ✅ | ✅ |  |
| `REQUESTED_GUILD_RENAME_RESULT` | newName, status | ✅ | ✅ |  |
| `REQUIRED_GUILD_RENAME_RESULT` | success | ✅ | ✅ |  |
| `TABARD_CANSAVE_CHANGED` |  | ✅ | ✅ |  |
| `TABARD_SAVE_PENDING` |  | ✅ | ✅ |  |
| `UNIT_GUILD_LEVEL` | newLevel | ✅ | ✅ |  |

## Tables (enums and structures)

### GuildNewsInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `isSticky` | bool |  |
| `isHeader` | bool |  |
| `newsType` | number |  |
| `whoText` | string? |  |
| `whatText` | string? |  |
| `newsDataID` | number |  |
| `data` | number[] |  |
| `weekday` | number |  |
| `day` | number |  |
| `month` | number |  |
| `year` | number |  |
| `guildMembersPresent` | number |  |

### GuildRenameStatus (Structure)
| Field | Type | Notes |
|---|---|---|
| `isNameChangeEnabled` | bool |  |
| `isPlayerGuildMaster` | bool |  |
| `refundEligibleEndTime` | time_t |  |
| `nextRenameTime` | time_t |  |
| `renamePrice` | WOWMONEY |  |
| `refundAmount` | WOWMONEY |  |
| `currentGuildMoney` | WOWMONEY |  |
| `result` | GuildErrorType |  |
| `oldGuildName` | cstring |  |
| `reservedName` | cstring |  |
| `reservedNameExpirationTime` | time_t |  |

