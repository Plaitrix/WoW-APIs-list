# ClubFinderInfo (`C_ClubFinder`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ClubFinder.ApplicantAcceptClubInvite(clubFinderGUID)` |  | ✅ | ✅ | restricted |
| `C_ClubFinder.ApplicantDeclineClubInvite(clubFinderGUID)` |  | ✅ | ✅ | restricted |
| `C_ClubFinder.CancelMembershipRequest(clubFinderGUID)` |  | ✅ | ✅ | restricted |
| `C_ClubFinder.CheckAllPlayerApplicantSettings()` |  | ✅ | ✅ |  |
| `C_ClubFinder.ClearAllFinderCache()` |  | ✅ | ✅ |  |
| `C_ClubFinder.ClearClubApplicantsCache()` |  | ✅ | ✅ |  |
| `C_ClubFinder.ClearClubFinderPostingsCache()` |  | ✅ | ✅ |  |
| `C_ClubFinder.DoesPlayerBelongToClubFromClubGUID(clubFinderGUID)` | belongsToClub | ✅ | ✅ |  |
| `C_ClubFinder.GetClubFinderDisableReason()` | disableReason | ✅ | ✅ |  |
| `C_ClubFinder.GetClubRecruitmentSettings()` | settings | ✅ | ✅ |  |
| `C_ClubFinder.GetClubTypeFromFinderGUID(clubFinderGUID)` | clubType | ✅ | ✅ |  |
| `C_ClubFinder.GetFocusIndexFromFlag(flags)` | index | ✅ | ✅ |  |
| `C_ClubFinder.GetPlayerApplicantLocaleFlags()` | localeFlags | ✅ | ✅ |  |
| `C_ClubFinder.GetPlayerApplicantSettings()` | settings | ✅ | ✅ |  |
| `C_ClubFinder.GetPlayerClubApplicationStatus(clubFinderGUID)` | clubStatus | ✅ | ✅ |  |
| `C_ClubFinder.GetPlayerSettingsFocusFlagsSelectedCount()` | focusCount | ✅ | ✅ |  |
| `C_ClubFinder.GetPostingIDFromClubFinderGUID(clubFinderGUID)` | postingID | ✅ | ✅ |  |
| `C_ClubFinder.GetRecruitingClubInfoFromClubID(clubId)` | clubInfo | ✅ | ✅ |  |
| `C_ClubFinder.GetRecruitingClubInfoFromFinderGUID(clubFinderGUID)` | clubInfo | ✅ | ✅ |  |
| `C_ClubFinder.GetStatusOfPostingFromClubId(postingID)` | postingFlags | ✅ | ✅ |  |
| `C_ClubFinder.GetTotalMatchingCommunityListSize()` | totalSize | ✅ | ✅ |  |
| `C_ClubFinder.GetTotalMatchingGuildListSize()` | totalSize | ✅ | ✅ |  |
| `C_ClubFinder.HasAlreadyAppliedToLinkedPosting(clubFinderGUID)` | hasAlreadyApplied | ✅ | ✅ |  |
| `C_ClubFinder.HasPostingBeenDelisted(postingID)` | postingDelisted | ✅ | ✅ |  |
| `C_ClubFinder.IsCommunityFinderEnabled()` | isEnabled | ✅ | ✅ |  |
| `C_ClubFinder.IsEnabled()` | isEnabled | ✅ | ✅ |  |
| `C_ClubFinder.IsListingEnabledFromFlags(flags)` | isListed | ✅ | ✅ |  |
| `C_ClubFinder.IsPostingBanned(postingID)` | postingBanned | ✅ | ✅ |  |
| `C_ClubFinder.IsValidSearchString(name)` | isApproved | ✅ | ✅ |  |
| `C_ClubFinder.LookupClubPostingFromClubFinderGUID(clubFinderGUID, isLinkedPosting)` |  | ✅ | ✅ |  |
| `C_ClubFinder.PlayerGetClubInvitationList()` | inviteList | ✅ | ✅ |  |
| `C_ClubFinder.PlayerRequestPendingClubsList(type)` |  | ✅ | ✅ |  |
| `C_ClubFinder.PlayerReturnPendingCommunitiesList()` | info | ✅ | ✅ |  |
| `C_ClubFinder.PlayerReturnPendingGuildsList()` | info | ✅ | ✅ |  |
| `C_ClubFinder.PostClub(clubId, itemLevelRequirement, name, description, avatarId, specs, type, crossFaction)` | succesful | ✅ | ✅ | restricted |
| `C_ClubFinder.RequestApplicantList(type)` |  | ✅ | ✅ |  |
| `C_ClubFinder.RequestClubsList(guildListRequested, searchString, specIDs)` |  | ✅ | ✅ | restricted |
| `C_ClubFinder.RequestMembershipToClub(clubFinderGUID, comment, specIDs)` |  | ✅ | ✅ | restricted |
| `C_ClubFinder.RequestNextCommunityPage(startingIndex, pageSize)` |  | ✅ | ✅ |  |
| `C_ClubFinder.RequestNextGuildPage(startingIndex, pageSize)` |  | ✅ | ✅ |  |
| `C_ClubFinder.RequestPostingInformationFromClubId(clubId)` | success | ✅ | ✅ |  |
| `C_ClubFinder.RequestSubscribedClubPostingIDs()` |  | ✅ | ✅ |  |
| `C_ClubFinder.ResetClubPostingMapCache()` |  | ✅ | ✅ |  |
| `C_ClubFinder.RespondToApplicant(clubFinderGUID, playerGUID, shouldAccept, requestType, playerName, forceAccept, [reported])` |  | ✅ | ✅ | restricted |
| `C_ClubFinder.ReturnClubApplicantList(clubId)` | info | ✅ | ✅ |  |
| `C_ClubFinder.ReturnMatchingCommunityList()` | recruitingClubs | ✅ | ✅ |  |
| `C_ClubFinder.ReturnMatchingGuildList()` | recruitingClubs | ✅ | ✅ |  |
| `C_ClubFinder.ReturnPendingClubApplicantList(clubId)` | info | ✅ | ✅ |  |
| `C_ClubFinder.SendChatWhisper(clubFinderGUID, playerGUID, applicantType, name)` |  | ✅ | ✅ |  |
| `C_ClubFinder.SetAllRecruitmentSettings(value)` |  | ✅ | ✅ |  |
| `C_ClubFinder.SetPlayerApplicantLocaleFlags(localeFlags)` |  | ✅ | ✅ |  |
| `C_ClubFinder.SetPlayerApplicantSettings(index, checked)` |  | ✅ | ✅ |  |
| `C_ClubFinder.SetRecruitmentLocale(locale)` |  | ✅ | ✅ |  |
| `C_ClubFinder.SetRecruitmentSettings(index, checked)` |  | ✅ | ✅ |  |
| `C_ClubFinder.ShouldShowClubFinder()` | shouldShow | ✅ | ✅ |  |

### Signatures

#### C_ClubFinder.ApplicantAcceptClubInvite
```lua
C_ClubFinder.ApplicantAcceptClubInvite(clubFinderGUID: WOWGUID)
```
Flags: restricted, secret args only when untainted

#### C_ClubFinder.ApplicantDeclineClubInvite
```lua
C_ClubFinder.ApplicantDeclineClubInvite(clubFinderGUID: WOWGUID)
```
Flags: restricted, secret args only when untainted

#### C_ClubFinder.CancelMembershipRequest
```lua
C_ClubFinder.CancelMembershipRequest(clubFinderGUID: WOWGUID)
```
Flags: restricted, secret args only when untainted

#### C_ClubFinder.CheckAllPlayerApplicantSettings
```lua
C_ClubFinder.CheckAllPlayerApplicantSettings()
```

#### C_ClubFinder.ClearAllFinderCache
```lua
C_ClubFinder.ClearAllFinderCache()
```

#### C_ClubFinder.ClearClubApplicantsCache
```lua
C_ClubFinder.ClearClubApplicantsCache()
```

#### C_ClubFinder.ClearClubFinderPostingsCache
```lua
C_ClubFinder.ClearClubFinderPostingsCache()
```

#### C_ClubFinder.DoesPlayerBelongToClubFromClubGUID
```lua
C_ClubFinder.DoesPlayerBelongToClubFromClubGUID(clubFinderGUID: WOWGUID) -> belongsToClub: bool
```
Flags: secret args only when untainted

#### C_ClubFinder.GetClubFinderDisableReason
```lua
C_ClubFinder.GetClubFinderDisableReason() -> disableReason: ClubFinderDisableReason?
```

#### C_ClubFinder.GetClubRecruitmentSettings
```lua
C_ClubFinder.GetClubRecruitmentSettings() -> settings: ClubSettingsInfo
```

#### C_ClubFinder.GetClubTypeFromFinderGUID
```lua
C_ClubFinder.GetClubTypeFromFinderGUID(clubFinderGUID: WOWGUID) -> clubType: ClubFinderRequestType
```
Flags: secret args only when untainted

#### C_ClubFinder.GetFocusIndexFromFlag
```lua
C_ClubFinder.GetFocusIndexFromFlag(flags: number) -> index: number
```
Flags: secret args only when untainted

#### C_ClubFinder.GetPlayerApplicantLocaleFlags
```lua
C_ClubFinder.GetPlayerApplicantLocaleFlags() -> localeFlags: number
```

#### C_ClubFinder.GetPlayerApplicantSettings
```lua
C_ClubFinder.GetPlayerApplicantSettings() -> settings: ClubSettingsInfo
```

#### C_ClubFinder.GetPlayerClubApplicationStatus
```lua
C_ClubFinder.GetPlayerClubApplicationStatus(clubFinderGUID: WOWGUID) -> clubStatus: PlayerClubRequestStatus
```
Flags: secret args only when untainted

#### C_ClubFinder.GetPlayerSettingsFocusFlagsSelectedCount
```lua
C_ClubFinder.GetPlayerSettingsFocusFlagsSelectedCount() -> focusCount: number
```

#### C_ClubFinder.GetPostingIDFromClubFinderGUID
```lua
C_ClubFinder.GetPostingIDFromClubFinderGUID(clubFinderGUID: WOWGUID) -> postingID: number?
```
Flags: secret args only when untainted

#### C_ClubFinder.GetRecruitingClubInfoFromClubID
```lua
C_ClubFinder.GetRecruitingClubInfoFromClubID(clubId: ClubId) -> clubInfo: RecruitingClubInfo?
```
Flags: secret args only when untainted

#### C_ClubFinder.GetRecruitingClubInfoFromFinderGUID
```lua
C_ClubFinder.GetRecruitingClubInfoFromFinderGUID(clubFinderGUID: WOWGUID) -> clubInfo: RecruitingClubInfo
```
Flags: secret args only when untainted

#### C_ClubFinder.GetStatusOfPostingFromClubId
```lua
C_ClubFinder.GetStatusOfPostingFromClubId(postingID: ClubId) -> postingFlags: ClubFinderClubPostingStatusFlags[]
```
Flags: secret args only when untainted

#### C_ClubFinder.GetTotalMatchingCommunityListSize
```lua
C_ClubFinder.GetTotalMatchingCommunityListSize() -> totalSize: number
```

#### C_ClubFinder.GetTotalMatchingGuildListSize
```lua
C_ClubFinder.GetTotalMatchingGuildListSize() -> totalSize: number
```

#### C_ClubFinder.HasAlreadyAppliedToLinkedPosting
```lua
C_ClubFinder.HasAlreadyAppliedToLinkedPosting(clubFinderGUID: WOWGUID) -> hasAlreadyApplied: bool
```
Flags: secret args only when untainted

#### C_ClubFinder.HasPostingBeenDelisted
```lua
C_ClubFinder.HasPostingBeenDelisted(postingID: ClubId) -> postingDelisted: bool
```
Flags: secret args only when untainted

#### C_ClubFinder.IsCommunityFinderEnabled
```lua
C_ClubFinder.IsCommunityFinderEnabled() -> isEnabled: bool
```

#### C_ClubFinder.IsEnabled
```lua
C_ClubFinder.IsEnabled() -> isEnabled: bool
```

#### C_ClubFinder.IsListingEnabledFromFlags
```lua
C_ClubFinder.IsListingEnabledFromFlags(flags: number) -> isListed: bool
```
Flags: secret args only when untainted

#### C_ClubFinder.IsPostingBanned
```lua
C_ClubFinder.IsPostingBanned(postingID: ClubId) -> postingBanned: bool
```
Flags: secret args only when untainted

#### C_ClubFinder.IsValidSearchString
```lua
C_ClubFinder.IsValidSearchString(name: cstring) -> isApproved: bool
```
Flags: secret args only when untainted

#### C_ClubFinder.LookupClubPostingFromClubFinderGUID
```lua
C_ClubFinder.LookupClubPostingFromClubFinderGUID(clubFinderGUID: WOWGUID, isLinkedPosting: bool)
```
Flags: secret args only when untainted

#### C_ClubFinder.PlayerGetClubInvitationList
```lua
C_ClubFinder.PlayerGetClubInvitationList() -> inviteList: RecruitingClubInfo[]
```

#### C_ClubFinder.PlayerRequestPendingClubsList
```lua
C_ClubFinder.PlayerRequestPendingClubsList(type: ClubFinderRequestType)
```
Flags: secret args only when untainted

#### C_ClubFinder.PlayerReturnPendingCommunitiesList
```lua
C_ClubFinder.PlayerReturnPendingCommunitiesList() -> info: RecruitingClubInfo[]
```

#### C_ClubFinder.PlayerReturnPendingGuildsList
```lua
C_ClubFinder.PlayerReturnPendingGuildsList() -> info: RecruitingClubInfo[]
```

#### C_ClubFinder.PostClub
```lua
C_ClubFinder.PostClub(clubId: ClubId, itemLevelRequirement: number, name: string, description: string, avatarId: number, specs: number[], type: ClubFinderRequestType, crossFaction: bool) -> succesful: bool
```
Flags: restricted, secret args only when untainted

#### C_ClubFinder.RequestApplicantList
```lua
C_ClubFinder.RequestApplicantList(type: ClubFinderRequestType)
```
Flags: secret args only when untainted

#### C_ClubFinder.RequestClubsList
```lua
C_ClubFinder.RequestClubsList(guildListRequested: bool, searchString: string, specIDs: number[])
```
Flags: restricted, secret args only when untainted

#### C_ClubFinder.RequestMembershipToClub
```lua
C_ClubFinder.RequestMembershipToClub(clubFinderGUID: WOWGUID, comment: string, specIDs: number[])
```
Flags: restricted, secret args only when untainted

#### C_ClubFinder.RequestNextCommunityPage
```lua
C_ClubFinder.RequestNextCommunityPage(startingIndex: number, pageSize: number)
```
Flags: secret args only when untainted

#### C_ClubFinder.RequestNextGuildPage
```lua
C_ClubFinder.RequestNextGuildPage(startingIndex: number, pageSize: number)
```
Flags: secret args only when untainted

#### C_ClubFinder.RequestPostingInformationFromClubId
```lua
C_ClubFinder.RequestPostingInformationFromClubId(clubId: ClubId) -> success: bool
```
Flags: secret args only when untainted

#### C_ClubFinder.RequestSubscribedClubPostingIDs
```lua
C_ClubFinder.RequestSubscribedClubPostingIDs()
```

#### C_ClubFinder.ResetClubPostingMapCache
```lua
C_ClubFinder.ResetClubPostingMapCache()
```

#### C_ClubFinder.RespondToApplicant
```lua
C_ClubFinder.RespondToApplicant(clubFinderGUID: WOWGUID, playerGUID: WOWGUID, shouldAccept: bool, requestType: ClubFinderRequestType, playerName: string, forceAccept: bool, reported: bool?)
```
Flags: restricted, secret args only when untainted

#### C_ClubFinder.ReturnClubApplicantList
```lua
C_ClubFinder.ReturnClubApplicantList(clubId: ClubId) -> info: ClubFinderApplicantInfo[]
```
Flags: secret args only when untainted

#### C_ClubFinder.ReturnMatchingCommunityList
```lua
C_ClubFinder.ReturnMatchingCommunityList() -> recruitingClubs: RecruitingClubInfo[]
```

#### C_ClubFinder.ReturnMatchingGuildList
```lua
C_ClubFinder.ReturnMatchingGuildList() -> recruitingClubs: RecruitingClubInfo[]
```

#### C_ClubFinder.ReturnPendingClubApplicantList
```lua
C_ClubFinder.ReturnPendingClubApplicantList(clubId: ClubId) -> info: ClubFinderApplicantInfo[]
```
Flags: secret args only when untainted

#### C_ClubFinder.SendChatWhisper
```lua
C_ClubFinder.SendChatWhisper(clubFinderGUID: WOWGUID, playerGUID: WOWGUID, applicantType: ClubFinderRequestType, name: string)
```
Flags: secret args only when untainted

#### C_ClubFinder.SetAllRecruitmentSettings
```lua
C_ClubFinder.SetAllRecruitmentSettings(value: number)
```
Flags: secret args only when untainted

#### C_ClubFinder.SetPlayerApplicantLocaleFlags
```lua
C_ClubFinder.SetPlayerApplicantLocaleFlags(localeFlags: number)
```
Flags: secret args only when untainted

#### C_ClubFinder.SetPlayerApplicantSettings
```lua
C_ClubFinder.SetPlayerApplicantSettings(index: number, checked: bool)
```
Flags: secret args only when untainted

#### C_ClubFinder.SetRecruitmentLocale
```lua
C_ClubFinder.SetRecruitmentLocale(locale: number)
```
Flags: secret args only when untainted

#### C_ClubFinder.SetRecruitmentSettings
```lua
C_ClubFinder.SetRecruitmentSettings(index: number, checked: bool)
```
Flags: secret args only when untainted

#### C_ClubFinder.ShouldShowClubFinder
```lua
C_ClubFinder.ShouldShowClubFinder() -> shouldShow: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `CLUB_FINDER_APPLICANT_INVITE_RECIEVED` | clubFinderGUIDs | ✅ | ✅ |  |
| `CLUB_FINDER_APPLICATIONS_UPDATED` | type, clubFinderGUIDs | ✅ | ✅ |  |
| `CLUB_FINDER_CAN_WHISPER_APPLICANT` | applicant | ✅ | ✅ |  |
| `CLUB_FINDER_CLUB_LIST_RETURNED` | type | ✅ | ✅ |  |
| `CLUB_FINDER_CLUB_REPORTED` | type, clubFinderGUID | ✅ | ✅ |  |
| `CLUB_FINDER_COMMUNITY_OFFLINE_JOIN` | clubId | ✅ | ✅ |  |
| `CLUB_FINDER_ENABLED_OR_DISABLED` |  | ✅ | ✅ |  |
| `CLUB_FINDER_GUILD_REALM_NAME_UPDATED` | clubFinderGUID, realmName | ✅ | ✅ |  |
| `CLUB_FINDER_LINKED_CLUB_RETURNED` | clubInfo | ✅ | ✅ |  |
| `CLUB_FINDER_MEMBERSHIP_LIST_CHANGED` |  | ✅ | ✅ |  |
| `CLUB_FINDER_PLAYER_PENDING_LIST_RECIEVED` | type | ✅ | ✅ |  |
| `CLUB_FINDER_POST_UPDATED` | clubFinderGUIDs | ✅ | ✅ |  |
| `CLUB_FINDER_RECRUITMENT_POST_RETURNED` | type | ✅ | ✅ |  |
| `CLUB_FINDER_RECRUITS_UPDATED` | type | ✅ | ✅ |  |
| `CLUB_FINDER_RECRUIT_LIST_CHANGED` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### ClubFinderApplicantInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `clubFinderGUID` | WOWGUID |  |
| `playerGUID` | WOWGUID |  |
| `closed` | number |  |
| `name` | string |  |
| `message` | string |  |
| `level` | number |  |
| `classID` | number |  |
| `ilvl` | number |  |
| `specIds` | number[] |  |
| `requestStatus` | PlayerClubRequestStatus |  |
| `lookupSuccess` | bool |  |
| `lastUpdatedTime` | BigInteger |  |
| `faction` | number |  |

### ClubFinderApplicationUpdateType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | ClubFinderApplicationUpdateType | = 0 |
| `AcceptInvite` | ClubFinderApplicationUpdateType | = 1 |
| `DeclineInvite` | ClubFinderApplicationUpdateType | = 2 |
| `Cancel` | ClubFinderApplicationUpdateType | = 3 |

### ClubFinderClubPostingStatusFlags (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | ClubFinderClubPostingStatusFlags | = 0 |
| `NeedsCacheUpdate` | ClubFinderClubPostingStatusFlags | = 1 |
| `ForceDescriptionChange` | ClubFinderClubPostingStatusFlags | = 2 |
| `ForceNameChange` | ClubFinderClubPostingStatusFlags | = 3 |
| `UnderReview` | ClubFinderClubPostingStatusFlags | = 4 |
| `Banned` | ClubFinderClubPostingStatusFlags | = 5 |
| `FakePost` | ClubFinderClubPostingStatusFlags | = 6 |
| `PendingDelete` | ClubFinderClubPostingStatusFlags | = 7 |
| `PostDelisted` | ClubFinderClubPostingStatusFlags | = 8 |

### ClubFinderDisableReason (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Muted` | ClubFinderDisableReason | = 0 |
| `Silenced` | ClubFinderDisableReason | = 1 |
| `VeteranTrial` | ClubFinderDisableReason | = 2 |

### ClubFinderPostingReportType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `PostersName` | ClubFinderPostingReportType | = 0 |
| `ClubName` | ClubFinderPostingReportType | = 1 |
| `PostingDescription` | ClubFinderPostingReportType | = 2 |
| `ApplicantsName` | ClubFinderPostingReportType | = 3 |
| `JoinNote` | ClubFinderPostingReportType | = 4 |

### ClubFinderRequestType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | ClubFinderRequestType | = 0 |
| `Guild` | ClubFinderRequestType | = 1 |
| `Community` | ClubFinderRequestType | = 2 |
| `All` | ClubFinderRequestType | = 3 |

### ClubFinderSettingFlags (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | ClubFinderSettingFlags | = 0 |
| `Dungeons` | ClubFinderSettingFlags | = 1 |
| `Raids` | ClubFinderSettingFlags | = 2 |
| `PvP` | ClubFinderSettingFlags | = 3 |
| `RP` | ClubFinderSettingFlags | = 4 |
| `Social` | ClubFinderSettingFlags | = 5 |
| `Small` | ClubFinderSettingFlags | = 6 |
| `Medium` | ClubFinderSettingFlags | = 7 |
| `Large` | ClubFinderSettingFlags | = 8 |
| `Tank` | ClubFinderSettingFlags | = 9 |
| `Healer` | ClubFinderSettingFlags | = 10 |
| `Damage` | ClubFinderSettingFlags | = 11 |
| `EnableListing` | ClubFinderSettingFlags | = 12 |
| `MaxLevelOnly` | ClubFinderSettingFlags | = 13 |
| `AutoAccept` | ClubFinderSettingFlags | = 14 |
| `FactionHorde` | ClubFinderSettingFlags | = 15 |
| `FactionAlliance` | ClubFinderSettingFlags | = 16 |
| `FactionNeutral` | ClubFinderSettingFlags | = 17 |
| `SortRelevance` | ClubFinderSettingFlags | = 18 |
| `SortMemberCount` | ClubFinderSettingFlags | = 19 |
| `SortNewest` | ClubFinderSettingFlags | = 20 |
| `LanguageReserved1` | ClubFinderSettingFlags | = 21 |
| `LanguageReserved2` | ClubFinderSettingFlags | = 22 |
| `LanguageReserved3` | ClubFinderSettingFlags | = 23 |
| `LanguageReserved4` | ClubFinderSettingFlags | = 24 |
| `LanguageReserved5` | ClubFinderSettingFlags | = 25 |

### ClubSettingsInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `playStyleDungeon` | bool |  |
| `playStyleRaids` | bool |  |
| `playStylePvp` | bool |  |
| `playStyleRP` | bool |  |
| `playStyleSocial` | bool |  |
| `roleTank` | bool |  |
| `roleHealer` | bool |  |
| `roleDps` | bool |  |
| `sizeSmall` | bool |  |
| `sizeMedium` | bool |  |
| `sizeLarge` | bool |  |
| `maxLevelOnly` | bool |  |
| `enableListing` | bool |  |
| `sortRelevance` | bool |  |
| `sortMembers` | bool |  |
| `sortNewest` | bool |  |
| `autoAccept` | bool |  |
| `crossFaction` | bool |  |

### PlayerClubRequestStatus (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | PlayerClubRequestStatus | = 0 |
| `Pending` | PlayerClubRequestStatus | = 1 |
| `AutoApproved` | PlayerClubRequestStatus | = 2 |
| `Declined` | PlayerClubRequestStatus | = 3 |
| `Approved` | PlayerClubRequestStatus | = 4 |
| `Joined` | PlayerClubRequestStatus | = 5 |
| `JoinedAnother` | PlayerClubRequestStatus | = 6 |
| `Canceled` | PlayerClubRequestStatus | = 7 |

### RecruitingClubInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `clubFinderGUID` | WOWGUID |  |
| `numActiveMembers` | number |  |
| `name` | string |  |
| `comment` | string |  |
| `guildLeader` | string |  |
| `isGuild` | bool |  |
| `emblemInfo` | number |  |
| `tabardInfo` | GuildTabardInfo? |  |
| `recruitingSpecIds` | number[] |  |
| `recruitmentFlags` | number |  |
| `localeSet` | bool |  |
| `recruitmentLocale` | number |  |
| `minILvl` | number |  |
| `cached` | number |  |
| `cacheRequested` | number |  |
| `lastPosterGUID` | WOWGUID |  |
| `clubId` | ClubId |  |
| `lastUpdatedTime` | BigInteger |  |
| `isCrossFaction` | bool |  |
| `realmName` | string? |  |

