# LFGList (`C_LFGList`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_LFGList.CanActiveEntryUseAutoAccept()` | canUseAutoAccept | ✅ | ✅ |  |
| `C_LFGList.CanCreateQuestGroup(questID)` | canCreate | ✅ | ✅ |  |
| `C_LFGList.CanCreateScenarioGroup(scenarioID)` | canCreate | ✅ | ✅ |  |
| `C_LFGList.ClearApplicationTextFields()` |  | ✅ | ✅ |  |
| `C_LFGList.ClearCreationTextFields()` |  | ✅ | ✅ |  |
| `C_LFGList.ClearSearchTextFields()` |  | ✅ | ✅ |  |
| `C_LFGList.ConfirmCensoredActiveEntry()` |  | ✅ | ✅ |  |
| `C_LFGList.CopyActiveEntryInfoToCreationFields()` |  | ✅ | ✅ |  |
| `C_LFGList.CreateListing(createData)` | success | ✅ | ✅ | restricted |
| `C_LFGList.CreateScenarioListing(activityID, itemLevel, autoAccept, privateGroup, scenarioID)` | canCreate | ✅ | ✅ |  |
| `C_LFGList.DoesCensoredTextMatch(name, comment)` | isMatch | ✅ | ✅ |  |
| `C_LFGList.DoesEntryTitleMatchPrebuiltTitle(activityID, groupID, [playstyle], [generalPlaystyle])` | matches | ✅ | ✅ |  |
| `C_LFGList.GetActiveEntryInfo()` | entryData | ✅ | ✅ | secret in chat lockdown |
| `C_LFGList.GetActivityFullName(activityID, [questID], [showWarmode])` | fullName | ✅ | ✅ |  |
| `C_LFGList.GetActivityGroupInfo(groupID)` | name, orderIndex | ✅ | ✅ |  |
| `C_LFGList.GetActivityInfoTable(activityID, [questID], [showWarmode])` | activityInfo | ✅ | ✅ |  |
| `C_LFGList.GetAdvancedFilter()` | options | ✅ | ✅ |  |
| `C_LFGList.GetApplicantBestDungeonScore(localID, applicantIndex)` | bestDungeonScoreForListing | ✅ | ✅ |  |
| `C_LFGList.GetApplicantDungeonScoreForListing(localID, applicantIndex, activityID)` | bestDungeonScoreForListing | ✅ | ✅ |  |
| `C_LFGList.GetApplicantInfo(applicantID)` | applicantData | ✅ | ✅ | secret in chat lockdown |
| `C_LFGList.GetApplicantPvpRatingInfoForListing(localID, applicantIndex, activityID)` | pvpRatingInfo | ✅ | ✅ |  |
| `C_LFGList.GetAvailableActivityGroups(categoryID, filter)` | activityIDs | ✅ | ✅ |  |
| `C_LFGList.GetFilteredSearchResults()` | totalResultsFound, filteredResults | ✅ | ✅ |  |
| `C_LFGList.GetGroupLeaverCountsByRole()` | tankLeavers, healerLeavers, damageLeavers | ✅ | ✅ |  |
| `C_LFGList.GetKeystoneForActivity(activityID)` | level | ✅ | ✅ |  |
| `C_LFGList.GetLfgCategoryInfo(categoryID)` | categoryData | ✅ | ✅ |  |
| `C_LFGList.GetOwnedKeystoneActivityAndGroupAndLevel(getTimewalking)` | activityID, groupID, keystoneLevel | ✅ | ✅ |  |
| `C_LFGList.GetPlaystyleString(playstyle, generalPlaystyle, activityInfo)` | playstyleString | ✅ | ✅ |  |
| `C_LFGList.GetPremadeGroupFinderStyle()` | style | ✅ | ✅ |  |
| `C_LFGList.GetSearchResultInfo(searchResultID)` | searchResultData | ✅ | ✅ | secret in chat lockdown |
| `C_LFGList.GetSearchResultLeaderInfo(searchResultID)` | leaderInfo | ✅ | ✅ | secret in chat lockdown |
| `C_LFGList.GetSearchResultPlayerInfo(searchResultID, memberIndex)` | playerInfo | ✅ | ✅ | secret in chat lockdown |
| `C_LFGList.GetSearchResults()` | totalResultsFound, results | ✅ | ✅ |  |
| `C_LFGList.HasActiveEntryInfo()` | hasActiveEntryInfo | ✅ | ✅ |  |
| `C_LFGList.HasSearchResultInfo(searchResultID)` | hasSearchResultInfo | ✅ | ✅ |  |
| `C_LFGList.IsCensoredActiveEntryUnresolved()` | isUnresolved | ✅ | ✅ |  |
| `C_LFGList.IsPlayerAuthenticatedForLFG([activityCategoryID])` | isAuthenticated | ✅ | ✅ |  |
| `C_LFGList.IsPlayerValidForEndgameFieldEdits()` | isValid | ✅ | ✅ |  |
| `C_LFGList.IsPremadeGroupFinderEnabled()` | enabled | ✅ | ✅ |  |
| `C_LFGList.ListingUsesEndgameEditRestrictions(activityID)` | isEndgameListing | ✅ | ✅ |  |
| `C_LFGList.ReportGroupAsAdvertisement(searchResultID)` |  | ✅ | ✅ | restricted |
| `C_LFGList.RevealCensoredActiveEntry()` |  | ✅ | ✅ |  |
| `C_LFGList.RevealCensoredSearchResult(searchResultID)` |  | ✅ | ✅ |  |
| `C_LFGList.SaveAdvancedFilter(options)` |  | ✅ | ✅ |  |
| `C_LFGList.Search(categoryID, filter, preferredFilters, [languageFilter], [searchCrossFactionListings], [advancedFilter], [activityIDsFilter])` |  | ✅ | ✅ | restricted |
| `C_LFGList.SetEntryTitle(activityID, groupID, [playstyle], [generalPlaystyle])` |  | ✅ | ✅ | restricted |
| `C_LFGList.SetSearchToActivity(activityID)` |  | ✅ | ✅ |  |
| `C_LFGList.SetSearchToQuestID(questID)` |  | ✅ | ✅ |  |
| `C_LFGList.SetSearchToScenarioID(scenarioID)` |  | ✅ | ✅ |  |
| `C_LFGList.UpdateListing(createData)` | success | ✅ | ✅ | restricted |
| `C_LFGList.ValidateRequiredDungeonScore(dungeonScore)` | passes | ✅ | ✅ |  |
| `C_LFGList.ValidateRequiredPvpRatingForActivity(activityID, rating)` | passes | ✅ | ✅ |  |

### Signatures

#### C_LFGList.CanActiveEntryUseAutoAccept
```lua
C_LFGList.CanActiveEntryUseAutoAccept() -> canUseAutoAccept: bool
```

#### C_LFGList.CanCreateQuestGroup
```lua
C_LFGList.CanCreateQuestGroup(questID: number) -> canCreate: bool
```
Flags: secret args only when untainted

#### C_LFGList.CanCreateScenarioGroup
```lua
C_LFGList.CanCreateScenarioGroup(scenarioID: number) -> canCreate: bool
```
Flags: secret args only when untainted

#### C_LFGList.ClearApplicationTextFields
```lua
C_LFGList.ClearApplicationTextFields()
```

#### C_LFGList.ClearCreationTextFields
```lua
C_LFGList.ClearCreationTextFields()
```

#### C_LFGList.ClearSearchTextFields
```lua
C_LFGList.ClearSearchTextFields()
```

#### C_LFGList.ConfirmCensoredActiveEntry
```lua
C_LFGList.ConfirmCensoredActiveEntry()
```

#### C_LFGList.CopyActiveEntryInfoToCreationFields
```lua
C_LFGList.CopyActiveEntryInfoToCreationFields()
```

#### C_LFGList.CreateListing
```lua
C_LFGList.CreateListing(createData: LfgListingCreateData) -> success: bool
```
Flags: restricted, secret args only when untainted

#### C_LFGList.CreateScenarioListing
```lua
C_LFGList.CreateScenarioListing(activityID: number, itemLevel: number, autoAccept: bool, privateGroup: bool, scenarioID: number) -> canCreate: bool
```
Flags: secret args only when untainted

#### C_LFGList.DoesCensoredTextMatch
```lua
C_LFGList.DoesCensoredTextMatch(name: cstring, comment: cstring) -> isMatch: bool
```
Flags: secret args only when untainted

#### C_LFGList.DoesEntryTitleMatchPrebuiltTitle
```lua
C_LFGList.DoesEntryTitleMatchPrebuiltTitle(activityID: number, groupID: number, playstyle: LFGEntryPlaystyle?, generalPlaystyle: LFGEntryGeneralPlaystyle?) -> matches: bool
```
Flags: secret args only when untainted

#### C_LFGList.GetActiveEntryInfo
```lua
C_LFGList.GetActiveEntryInfo() -> entryData: LfgEntryData
```
Flags: secret in chat lockdown

#### C_LFGList.GetActivityFullName
```lua
C_LFGList.GetActivityFullName(activityID: number, questID: number?, showWarmode: bool?) -> fullName: string
```
Flags: secret args only when untainted

#### C_LFGList.GetActivityGroupInfo
```lua
C_LFGList.GetActivityGroupInfo(groupID: number) -> name: string, orderIndex: number
```
Flags: secret args only when untainted

#### C_LFGList.GetActivityInfoTable
```lua
C_LFGList.GetActivityInfoTable(activityID: number, questID: number?, showWarmode: bool?) -> activityInfo: GroupFinderActivityInfo
```
Flags: secret args only when untainted

#### C_LFGList.GetAdvancedFilter
```lua
C_LFGList.GetAdvancedFilter() -> options: AdvancedFilterOptions
```

#### C_LFGList.GetApplicantBestDungeonScore
```lua
C_LFGList.GetApplicantBestDungeonScore(localID: number, applicantIndex: luaIndex) -> bestDungeonScoreForListing: BestDungeonScoreMapInfo
```
Flags: secret args only when untainted

#### C_LFGList.GetApplicantDungeonScoreForListing
```lua
C_LFGList.GetApplicantDungeonScoreForListing(localID: number, applicantIndex: luaIndex, activityID: number) -> bestDungeonScoreForListing: BestDungeonScoreMapInfo
```
Flags: secret args only when untainted

#### C_LFGList.GetApplicantInfo
```lua
C_LFGList.GetApplicantInfo(applicantID: number) -> applicantData: LfgApplicantData
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_LFGList.GetApplicantPvpRatingInfoForListing
```lua
C_LFGList.GetApplicantPvpRatingInfoForListing(localID: number, applicantIndex: luaIndex, activityID: number) -> pvpRatingInfo: PvpRatingInfo
```
Flags: secret args only when untainted

#### C_LFGList.GetAvailableActivityGroups
```lua
C_LFGList.GetAvailableActivityGroups(categoryID: number, filter: number) -> activityIDs: number[]
```
Flags: secret args only when untainted

#### C_LFGList.GetFilteredSearchResults
```lua
C_LFGList.GetFilteredSearchResults() -> totalResultsFound: number, filteredResults: number[]
```

#### C_LFGList.GetGroupLeaverCountsByRole
```lua
C_LFGList.GetGroupLeaverCountsByRole() -> tankLeavers: number, healerLeavers: number, damageLeavers: number
```

#### C_LFGList.GetKeystoneForActivity
```lua
C_LFGList.GetKeystoneForActivity(activityID: number) -> level: number
```
Flags: secret args only when untainted

#### C_LFGList.GetLfgCategoryInfo
```lua
C_LFGList.GetLfgCategoryInfo(categoryID: number) -> categoryData: LfgCategoryData
```
Flags: secret args only when untainted

#### C_LFGList.GetOwnedKeystoneActivityAndGroupAndLevel
```lua
C_LFGList.GetOwnedKeystoneActivityAndGroupAndLevel(getTimewalking: bool) -> activityID: number, groupID: number, keystoneLevel: number
```
Flags: secret args only when untainted

#### C_LFGList.GetPlaystyleString
```lua
C_LFGList.GetPlaystyleString(playstyle: LFGEntryPlaystyle, generalPlaystyle: LFGEntryGeneralPlaystyle, activityInfo: GroupFinderActivityInfo) -> playstyleString: string
```
Flags: secret args only when untainted

#### C_LFGList.GetPremadeGroupFinderStyle
```lua
C_LFGList.GetPremadeGroupFinderStyle() -> style: PremadeGroupFinderStyle
```

#### C_LFGList.GetSearchResultInfo
```lua
C_LFGList.GetSearchResultInfo(searchResultID: number) -> searchResultData: LfgSearchResultData
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_LFGList.GetSearchResultLeaderInfo
```lua
C_LFGList.GetSearchResultLeaderInfo(searchResultID: number) -> leaderInfo: LfgSearchResultPlayerInfo
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_LFGList.GetSearchResultPlayerInfo
```lua
C_LFGList.GetSearchResultPlayerInfo(searchResultID: number, memberIndex: luaIndex) -> playerInfo: LfgSearchResultPlayerInfo
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_LFGList.GetSearchResults
```lua
C_LFGList.GetSearchResults() -> totalResultsFound: number, results: number[]
```

#### C_LFGList.HasActiveEntryInfo
```lua
C_LFGList.HasActiveEntryInfo() -> hasActiveEntryInfo: bool
```

#### C_LFGList.HasSearchResultInfo
```lua
C_LFGList.HasSearchResultInfo(searchResultID: number) -> hasSearchResultInfo: bool
```
Flags: secret args only when untainted

#### C_LFGList.IsCensoredActiveEntryUnresolved
```lua
C_LFGList.IsCensoredActiveEntryUnresolved() -> isUnresolved: bool
```

#### C_LFGList.IsPlayerAuthenticatedForLFG
```lua
C_LFGList.IsPlayerAuthenticatedForLFG(activityCategoryID: number?) -> isAuthenticated: bool
```
Flags: secret args only when untainted

#### C_LFGList.IsPlayerValidForEndgameFieldEdits
```lua
C_LFGList.IsPlayerValidForEndgameFieldEdits() -> isValid: bool
```

#### C_LFGList.IsPremadeGroupFinderEnabled
```lua
C_LFGList.IsPremadeGroupFinderEnabled() -> enabled: bool
```

#### C_LFGList.ListingUsesEndgameEditRestrictions
```lua
C_LFGList.ListingUsesEndgameEditRestrictions(activityID: number) -> isEndgameListing: bool
```
Flags: secret args only when untainted

#### C_LFGList.ReportGroupAsAdvertisement
```lua
C_LFGList.ReportGroupAsAdvertisement(searchResultID: number)
```
Flags: restricted, secret args only when untainted

#### C_LFGList.RevealCensoredActiveEntry
```lua
C_LFGList.RevealCensoredActiveEntry()
```

#### C_LFGList.RevealCensoredSearchResult
```lua
C_LFGList.RevealCensoredSearchResult(searchResultID: number)
```
Flags: secret args only when untainted

#### C_LFGList.SaveAdvancedFilter
```lua
C_LFGList.SaveAdvancedFilter(options: AdvancedFilterOptions)
```
Flags: secret args only when untainted

#### C_LFGList.Search
```lua
C_LFGList.Search(categoryID: number, filter: number, preferredFilters: number, languageFilter: WowLocale?, searchCrossFactionListings: bool?, advancedFilter: AdvancedFilterOptions?, activityIDsFilter: number[]?)
```
Flags: restricted, secret args only when untainted

#### C_LFGList.SetEntryTitle
```lua
C_LFGList.SetEntryTitle(activityID: number, groupID: number, playstyle: LFGEntryPlaystyle?, generalPlaystyle: LFGEntryGeneralPlaystyle?)
```
Flags: restricted, secret args only when untainted

#### C_LFGList.SetSearchToActivity
```lua
C_LFGList.SetSearchToActivity(activityID: number)
```
Flags: secret args only when untainted

#### C_LFGList.SetSearchToQuestID
```lua
C_LFGList.SetSearchToQuestID(questID: number)
```
Flags: secret args only when untainted

#### C_LFGList.SetSearchToScenarioID
```lua
C_LFGList.SetSearchToScenarioID(scenarioID: number)
```
Flags: secret args only when untainted

#### C_LFGList.UpdateListing
```lua
C_LFGList.UpdateListing(createData: LfgListingCreateData) -> success: bool
```
Flags: restricted, secret args only when untainted

#### C_LFGList.ValidateRequiredDungeonScore
```lua
C_LFGList.ValidateRequiredDungeonScore(dungeonScore: number) -> passes: bool
```
Flags: secret args only when untainted

#### C_LFGList.ValidateRequiredPvpRatingForActivity
```lua
C_LFGList.ValidateRequiredPvpRatingForActivity(activityID: number, rating: number) -> passes: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `LFG_GROUP_DELISTED_LEADERSHIP_CHANGE` | listingName, automaticDelistTimeRemaining | ✅ | ✅ |  |
| `LFG_LIST_ACTIVE_ENTRY_UPDATE` | created | ✅ | ✅ |  |
| `LFG_LIST_APPLICANT_LIST_UPDATED` | newPendingEntry, newPendingEntryWithData | ✅ | ✅ |  |
| `LFG_LIST_APPLICANT_UPDATED` | applicantID | ✅ | ✅ |  |
| `LFG_LIST_APPLICATION_STATUS_UPDATED` | searchResultID, newStatus, oldStatus, groupName | ✅ | ✅ |  |
| `LFG_LIST_AVAILABILITY_UPDATE` |  | ✅ | ✅ |  |
| `LFG_LIST_CENSORED_ACTIVE_ENTRY_UPDATE` | isCensored | ✅ | ✅ |  |
| `LFG_LIST_ENTRY_CREATION_FAILED` |  | ✅ | ✅ |  |
| `LFG_LIST_ENTRY_EXPIRED_TIMEOUT` |  | ✅ | ✅ |  |
| `LFG_LIST_ENTRY_EXPIRED_TOO_MANY_PLAYERS` |  | ✅ | ✅ |  |
| `LFG_LIST_JOINED_GROUP` | searchResultID, groupName | ✅ | ✅ |  |
| `LFG_LIST_REVEALED_CENSORED_ACTIVE_ENTRY` |  | ✅ | ✅ |  |
| `LFG_LIST_SEARCH_FAILED` | reason | ✅ | ✅ |  |
| `LFG_LIST_SEARCH_RESULTS_RECEIVED` |  | ✅ | ✅ |  |
| `LFG_LIST_SEARCH_RESULT_UPDATED` | searchResultID | ✅ | ✅ |  |
| `LFG_LIST_SHOW_SEARCH` | activityIDsFilter, showAllLevelRanges | ✅ | ✅ |  |
| `LFG_LIST_UPDATE_SEARCH_RESULTS` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### AdvancedFilterOptions (Structure)
| Field | Type | Notes |
|---|---|---|
| `needsTank` | bool | default False |
| `needsHealer` | bool | default False |
| `needsDamage` | bool | default False |
| `needsMyClass` | bool | default False |
| `hasTank` | bool | default False |
| `hasHealer` | bool | default False |
| `activities` | number[] | Activity group IDs to filter by. |
| `minimumRating` | number | default 0 |
| `difficultyNormal` | bool | default False |
| `difficultyHeroic` | bool | default False |
| `difficultyMythic` | bool | default False |
| `difficultyMythicPlus` | bool | default False |
| `generalPlaystyle1` | bool | default False |
| `generalPlaystyle2` | bool | default False |
| `generalPlaystyle3` | bool | default False |
| `generalPlaystyle4` | bool | default False |

### BestDungeonScoreMapInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `mapScore` | number |  |
| `mapName` | string |  |
| `bestRunLevel` | number |  |
| `finishedSuccess` | bool |  |
| `bestRunDurationMs` | number |  |
| `bestLevelIncrement` | number |  |

### GroupFinderActivityInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `fullName` | string |  |
| `shortName` | string |  |
| `categoryID` | number |  |
| `groupFinderActivityGroupID` | number |  |
| `ilvlSuggestion` | number |  |
| `filters` | number |  |
| `minLevel` | number |  |
| `minLevelSuggestion` | number |  |
| `maxLevelSuggestion` | number |  |
| `maxNumPlayers` | number |  |
| `displayType` | LFGListDisplayType |  |
| `orderIndex` | number |  |
| `useHonorLevel` | bool |  |
| `showQuickJoinToast` | bool |  |
| `isMythicPlusActivity` | bool |  |
| `isRatedPvpActivity` | bool |  |
| `isCurrentRaidActivity` | bool |  |
| `isPvpActivity` | bool |  |
| `isMythicActivity` | bool |  |
| `allowCrossFaction` | bool |  |
| `isHeroicActivity` | bool |  |
| `isNormalActivity` | bool |  |
| `mapID` | number |  |
| `difficultyID` | number |  |
| `redirectedDifficultyID` | number |  |
| `useDungeonRoleExpectations` | bool |  |

### LfgApplicantData (Structure)
| Field | Type | Notes |
|---|---|---|
| `applicantID` | number |  |
| `applicationStatus` | cstring |  |
| `pendingApplicationStatus` | cstring? |  |
| `numMembers` | number |  |
| `isNew` | bool |  |
| `comment` | kstringLfgListApplicant |  |
| `displayOrderID` | number |  |

### LfgCategoryData (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `searchPromptOverride` | cstring? |  |
| `separateRecommended` | bool |  |
| `autoChooseActivity` | bool |  |
| `preferCurrentArea` | bool |  |
| `showPlaystyleDropdown` | bool |  |
| `allowCrossFaction` | bool |  |

### LfgEntryData (Structure)
| Field | Type | Notes |
|---|---|---|
| `activityIDs` | number[] |  |
| `requiredItemLevel` | number |  |
| `requiredHonorLevel` | number |  |
| `name` | kstringLfgListApplicant |  |
| `comment` | kstringLfgListApplicant |  |
| `voiceChat` | kstringLfgListApplicant |  |
| `voiceMode` | LFGEntryVoiceMode |  |
| `censored` | bool |  |
| `duration` | time_t |  |
| `autoAccept` | bool |  |
| `privateGroup` | bool |  |
| `questID` | number? |  |
| `requiredDungeonScore` | number? |  |
| `requiredPvpRating` | number? |  |
| `playstyle` | LFGEntryPlaystyle? |  |
| `generalPlaystyle` | LFGEntryGeneralPlaystyle? |  |
| `isCrossFactionListing` | bool |  |
| `newPlayerFriendly` | bool |  |

### LfgListingCreateData (Structure)
| Field | Type | Notes |
|---|---|---|
| `activityIDs` | number[] |  |
| `questID` | number? |  |
| `isAutoAccept` | bool | default False |
| `isCrossFactionListing` | bool | default False |
| `isPrivateGroup` | bool | default False |
| `newPlayerFriendly` | bool | default False |
| `playstyle` | LFGEntryPlaystyle | default None |
| `generalPlaystyle` | LFGEntryGeneralPlaystyle | default None |
| `requiredDungeonScore` | number | default 0 |
| `requiredItemLevel` | number | default 0 |
| `requiredPvpRating` | number | default 0 |
| `voiceMode` | LFGEntryVoiceMode | default None |

### LfgSearchResultData (Structure)
| Field | Type | Notes |
|---|---|---|
| `searchResultID` | number |  |
| `activityIDs` | number[] |  |
| `leaderName` | string? |  |
| `name` | kstringLfgListSearch |  |
| `comment` | kstringLfgListSearch |  |
| `voiceChat` | kstringLfgListSearch |  |
| `voiceMode` | LFGEntryVoiceMode |  |
| `censored` | bool |  |
| `requiredItemLevel` | number |  |
| `requiredHonorLevel` | number |  |
| `hasSelf` | bool |  |
| `numMembers` | number |  |
| `numBNetFriends` | number |  |
| `numCharFriends` | number |  |
| `numGuildMates` | number |  |
| `isDelisted` | bool |  |
| `autoAccept` | bool |  |
| `isWarMode` | bool |  |
| `age` | time_t |  |
| `questID` | number? |  |
| `leaderOverallDungeonScore` | number? |  |
| `leaderDungeonScoreInfo` | BestDungeonScoreMapInfo[] |  |
| `leaderBestDungeonScoreInfo` | BestDungeonScoreMapInfo? |  |
| `leaderPvpRatingInfo` | PvpRatingInfo[] |  |
| `requiredDungeonScore` | number? |  |
| `requiredPvpRating` | number? |  |
| `playstyle` | LFGEntryPlaystyle? |  |
| `generalPlaystyle` | LFGEntryGeneralPlaystyle? |  |
| `crossFactionListing` | bool? |  |
| `leaderFactionGroup` | number |  |
| `newPlayerFriendly` | bool? |  |
| `partyGUID` | WOWGUID |  |

### LfgSearchResultPlayerInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string? |  |
| `level` | number? |  |
| `areaName` | cstring? |  |
| `className` | cstring |  |
| `classFilename` | cstring |  |
| `specName` | cstring? |  |
| `assignedRole` | cstring |  |
| `lfgRoles` | LFGRoles |  |
| `isLeader` | bool |  |
| `isLeaver` | bool | default False |

### PvpRatingInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `bracket` | number |  |
| `rating` | number |  |
| `activityName` | string |  |
| `tier` | number |  |

### WowLocale (Structure)
| Field | Type | Notes |
|---|---|---|
| `enUS` | bool | default False |
| `koKR` | bool | default False |
| `frFR` | bool | default False |
| `deDE` | bool | default False |
| `zhCN` | bool | default False |
| `zhTW` | bool | default False |
| `esES` | bool | default False |
| `esMX` | bool | default False |
| `ruRU` | bool | default False |
| `ptBR` | bool | default False |
| `itIT` | bool | default False |

