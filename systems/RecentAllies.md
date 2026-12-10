# RecentAllies (`C_RecentAllies`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_RecentAllies.CanSetRecentAllyNote(characterGUID)` | canSetNote | ✅ | ✅ |  |
| `C_RecentAllies.GetRecentAllies()` | recentAlliesData | ✅ | ✅ |  |
| `C_RecentAllies.GetRecentAllyByFullName(fullCharacterName)` | recentAllyData | ✅ | ✅ |  |
| `C_RecentAllies.GetRecentAllyByGUID(characterGUID)` | recentAllyData | ✅ | ✅ |  |
| `C_RecentAllies.IsInteractionCategoryFilterSupportedForCurrentGameType(interactionCategoryFilter)` | isInteractionCategoryFilterSupportedForCurrentGameType | ✅ | ✅ |  |
| `C_RecentAllies.IsRecentAllyByFullName(fullCharacterName)` | isRecentAlly | ✅ | ✅ |  |
| `C_RecentAllies.IsRecentAllyByGUID(characterGUID)` | isRecentAlly | ✅ | ✅ |  |
| `C_RecentAllies.IsRecentAllyDataReady()` | isReady | ✅ | ✅ |  |
| `C_RecentAllies.IsRecentAllyPinned(characterGUID)` | isPinned | ✅ | ✅ |  |
| `C_RecentAllies.IsSystemEnabled()` | isRecentAllySystemEnabled | ✅ | ✅ |  |
| `C_RecentAllies.IsSystemSupported()` | isRecentAllySystemSupported | ✅ | ✅ |  |
| `C_RecentAllies.SearchRecentAllies(searchInfo)` | recentAlliesData | ✅ | ✅ |  |
| `C_RecentAllies.SetRecentAllyNote(characterGUID, note)` |  | ✅ | ✅ |  |
| `C_RecentAllies.SetRecentAllyPinned(characterGUID, isPinned)` |  | ✅ | ✅ |  |
| `C_RecentAllies.TryRequestRecentAlliesData()` |  | ✅ | ✅ | restricted |

### Signatures

#### C_RecentAllies.CanSetRecentAllyNote
```lua
C_RecentAllies.CanSetRecentAllyNote(characterGUID: WOWGUID) -> canSetNote: bool
```
Flags: secret args only when untainted

#### C_RecentAllies.GetRecentAllies
```lua
C_RecentAllies.GetRecentAllies() -> recentAlliesData: RecentAllyData[]
```

#### C_RecentAllies.GetRecentAllyByFullName
```lua
C_RecentAllies.GetRecentAllyByFullName(fullCharacterName: cstring) -> recentAllyData: RecentAllyData?
```
Flags: secret args only when untainted

#### C_RecentAllies.GetRecentAllyByGUID
```lua
C_RecentAllies.GetRecentAllyByGUID(characterGUID: WOWGUID) -> recentAllyData: RecentAllyData?
```
Flags: secret args only when untainted

#### C_RecentAllies.IsInteractionCategoryFilterSupportedForCurrentGameType
```lua
C_RecentAllies.IsInteractionCategoryFilterSupportedForCurrentGameType(interactionCategoryFilter: RecentAlliesInteractionCategoryFilter) -> isInteractionCategoryFilterSupportedForCurrentGameType: bool
```
Flags: secret args only when untainted

#### C_RecentAllies.IsRecentAllyByFullName
```lua
C_RecentAllies.IsRecentAllyByFullName(fullCharacterName: cstring) -> isRecentAlly: bool
```
Flags: secret args only when untainted

#### C_RecentAllies.IsRecentAllyByGUID
```lua
C_RecentAllies.IsRecentAllyByGUID(characterGUID: WOWGUID) -> isRecentAlly: bool
```
Flags: secret args only when untainted

#### C_RecentAllies.IsRecentAllyDataReady
```lua
C_RecentAllies.IsRecentAllyDataReady() -> isReady: bool
```

#### C_RecentAllies.IsRecentAllyPinned
```lua
C_RecentAllies.IsRecentAllyPinned(characterGUID: WOWGUID) -> isPinned: bool
```
Flags: secret args only when untainted

#### C_RecentAllies.IsSystemEnabled
```lua
C_RecentAllies.IsSystemEnabled() -> isRecentAllySystemEnabled: bool
```

#### C_RecentAllies.IsSystemSupported
```lua
C_RecentAllies.IsSystemSupported() -> isRecentAllySystemSupported: bool
```

#### C_RecentAllies.SearchRecentAllies
```lua
C_RecentAllies.SearchRecentAllies(searchInfo: RecentAlliesSearchInfo) -> recentAlliesData: RecentAllyData[]
```
Flags: secret args only when untainted

#### C_RecentAllies.SetRecentAllyNote
```lua
C_RecentAllies.SetRecentAllyNote(characterGUID: WOWGUID, note: cstring)
```
Flags: secret args only when untainted

#### C_RecentAllies.SetRecentAllyPinned
```lua
C_RecentAllies.SetRecentAllyPinned(characterGUID: WOWGUID, isPinned: bool)
```
Flags: secret args only when untainted

#### C_RecentAllies.TryRequestRecentAlliesData
```lua
C_RecentAllies.TryRequestRecentAlliesData()
```
Flags: restricted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `LET_RECENT_ALLIES_SEE_LOCATION_SETTING_UPDATED` |  | ✅ | ✅ |  |
| `RECENT_ALLIES_CACHE_UPDATE` |  | ✅ | ✅ | unique |
| `RECENT_ALLIES_DATA_READY` |  | ✅ | ✅ |  |
| `RECENT_ALLIES_SYSTEM_STATUS_UPDATED` |  | ✅ | ✅ |  |
| `RECENT_ALLY_DATA_UPDATED` | characterGUID | ✅ | ✅ |  |

## Tables (enums and structures)

### RecentAlliesSearchInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `searchText` | string |  |
| `isOnline` | bool |  |
| `isDND` | bool |  |
| `isAFK` | bool |  |
| `isOffline` | bool |  |
| `interactionCategoryFilters` | RecentAlliesInteractionCategoryFilter[] |  |

### RecentAllyCharacterData (Structure)
| Field | Type | Notes |
|---|---|---|
| `guid` | WOWGUID |  |
| `name` | string |  |
| `fullName` | string |  |
| `realmName` | string |  |
| `level` | number |  |
| `classID` | number |  |
| `raceID` | number |  |
| `sex` | UnitSex |  |

### RecentAllyData (Structure)
| Field | Type | Notes |
|---|---|---|
| `stateData` | RecentAllyStateData |  |
| `characterData` | RecentAllyCharacterData |  |
| `interactionData` | RecentAllyInteractionData |  |

### RecentAllyInteraction (Structure)
| Field | Type | Notes |
|---|---|---|
| `type` | RolodexType |  |
| `description` | cstring |  |
| `timestamp` | time_t |  |
| `contextData` | RecentAllyInteractionContextData |  |

### RecentAllyInteractionContextData (Structure)
| Field | Type | Notes |
|---|---|---|
| `itemID` | number? |  |
| `locationName` | cstring? |  |
| `activityDifficultyID` | number? |  |
| `activityDifficultyLevel` | number? |  |

### RecentAllyInteractionData (Structure)
| Field | Type | Notes |
|---|---|---|
| `interactions` | RecentAllyInteraction[] |  |
| `note` | string? |  |

### RecentAllyStateData (Structure)
| Field | Type | Notes |
|---|---|---|
| `isOnline` | bool |  |
| `isDND` | bool |  |
| `isAFK` | bool |  |
| `isConvertedLegacyFriend` | bool |  |
| `pinExpirationDate` | time_t? |  |
| `friendRequestSentThisSession` | bool |  |
| `currentLocation` | string? |  |

