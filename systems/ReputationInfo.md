# ReputationInfo (`C_Reputation`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Reputation.AreLegacyReputationsShown()` | areLegacyReputationsShown | ✅ | ✅ |  |
| `C_Reputation.CollapseAllFactionHeaders()` |  | ✅ | ✅ |  |
| `C_Reputation.CollapseFactionHeader(factionSortIndex)` |  | ✅ | ✅ |  |
| `C_Reputation.ExpandAllFactionHeaders()` |  | ✅ | ✅ |  |
| `C_Reputation.ExpandFactionHeader(factionSortIndex)` |  | ✅ | ✅ |  |
| `C_Reputation.GetFactionDataByID(factionID)` | factionData | ✅ | ✅ |  |
| `C_Reputation.GetFactionDataByIndex(factionSortIndex)` | factionData | ✅ | ✅ |  |
| `C_Reputation.GetFactionParagonInfo(factionID)` | currentValue, threshold, rewardQuestID, hasRewardPending, tooLowLevelForParagon, paragonStorageLevel | ✅ | ✅ |  |
| `C_Reputation.GetGuildFactionData()` | guildFactionData | ✅ | ✅ |  |
| `C_Reputation.GetGuildRepExpirationTime()` | expirationTime | ✅ | ✅ |  |
| `C_Reputation.GetNumFactions()` | numFactions | ✅ | ✅ |  |
| `C_Reputation.GetReputationSortType()` | sortType | ✅ | ✅ |  |
| `C_Reputation.GetSelectedFaction()` | selectedFactionSortIndex | ✅ | ✅ |  |
| `C_Reputation.GetWatchedFactionData()` | watchedFactionData | ✅ | ✅ |  |
| `C_Reputation.IsAccountWideReputation(factionID)` | isAccountWide | ✅ | ✅ |  |
| `C_Reputation.IsFactionActive(factionSortIndex)` | isActive | ✅ | ✅ |  |
| `C_Reputation.IsFactionParagon(factionID)` | factionIsParagon | ✅ | ✅ |  |
| `C_Reputation.IsFactionParagonForCurrentPlayer(factionID)` | currentPlayerHasParagon | ✅ | ✅ |  |
| `C_Reputation.IsMajorFaction(factionID)` | isMajorFaction | ✅ | ✅ |  |
| `C_Reputation.RequestFactionParagonPreloadRewardData(factionID)` |  | ✅ | ✅ |  |
| `C_Reputation.SetFactionActive(factionSortIndex, setActive)` |  | ✅ | ✅ |  |
| `C_Reputation.SetLegacyReputationsShown(showLegacyReputations)` |  | ✅ | ✅ |  |
| `C_Reputation.SetReputationSortType(sortType)` |  | ✅ | ✅ |  |
| `C_Reputation.SetSelectedFaction(factionSortIndex)` |  | ✅ | ✅ |  |
| `C_Reputation.SetWatchedFactionByID(factionID)` |  | ✅ | ✅ |  |
| `C_Reputation.SetWatchedFactionByIndex(factionSortIndex)` |  | ✅ | ✅ |  |
| `C_Reputation.ToggleFactionAtWar(factionSortIndex)` |  | ✅ | ✅ |  |

### Signatures

#### C_Reputation.AreLegacyReputationsShown
```lua
C_Reputation.AreLegacyReputationsShown() -> areLegacyReputationsShown: bool
```

#### C_Reputation.CollapseAllFactionHeaders
```lua
C_Reputation.CollapseAllFactionHeaders()
```

#### C_Reputation.CollapseFactionHeader
```lua
C_Reputation.CollapseFactionHeader(factionSortIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_Reputation.ExpandAllFactionHeaders
```lua
C_Reputation.ExpandAllFactionHeaders()
```

#### C_Reputation.ExpandFactionHeader
```lua
C_Reputation.ExpandFactionHeader(factionSortIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_Reputation.GetFactionDataByID
```lua
C_Reputation.GetFactionDataByID(factionID: number) -> factionData: FactionData?
```
Flags: secret args only when untainted

#### C_Reputation.GetFactionDataByIndex
```lua
C_Reputation.GetFactionDataByIndex(factionSortIndex: luaIndex) -> factionData: FactionData?
```
Flags: secret args only when untainted

#### C_Reputation.GetFactionParagonInfo
```lua
C_Reputation.GetFactionParagonInfo(factionID: number) -> currentValue: number, threshold: number, rewardQuestID: number, hasRewardPending: bool, tooLowLevelForParagon: bool, paragonStorageLevel: number
```
Flags: secret args only when untainted

#### C_Reputation.GetGuildFactionData
```lua
C_Reputation.GetGuildFactionData() -> guildFactionData: FactionData?
```

#### C_Reputation.GetGuildRepExpirationTime
```lua
C_Reputation.GetGuildRepExpirationTime() -> expirationTime: number?
```

#### C_Reputation.GetNumFactions
```lua
C_Reputation.GetNumFactions() -> numFactions: number
```

#### C_Reputation.GetReputationSortType
```lua
C_Reputation.GetReputationSortType() -> sortType: ReputationSortType
```

#### C_Reputation.GetSelectedFaction
```lua
C_Reputation.GetSelectedFaction() -> selectedFactionSortIndex: luaIndex
```

#### C_Reputation.GetWatchedFactionData
```lua
C_Reputation.GetWatchedFactionData() -> watchedFactionData: FactionData?
```

#### C_Reputation.IsAccountWideReputation
```lua
C_Reputation.IsAccountWideReputation(factionID: number) -> isAccountWide: bool
```
Flags: secret args only when untainted

#### C_Reputation.IsFactionActive
```lua
C_Reputation.IsFactionActive(factionSortIndex: luaIndex) -> isActive: bool
```
Flags: secret args only when untainted

#### C_Reputation.IsFactionParagon
```lua
C_Reputation.IsFactionParagon(factionID: number) -> factionIsParagon: bool
```
Flags: secret args only when untainted

#### C_Reputation.IsFactionParagonForCurrentPlayer
```lua
C_Reputation.IsFactionParagonForCurrentPlayer(factionID: number) -> currentPlayerHasParagon: bool
```
Flags: secret args only when untainted

#### C_Reputation.IsMajorFaction
```lua
C_Reputation.IsMajorFaction(factionID: number) -> isMajorFaction: bool
```
Flags: secret args only when untainted

#### C_Reputation.RequestFactionParagonPreloadRewardData
```lua
C_Reputation.RequestFactionParagonPreloadRewardData(factionID: number)
```
Flags: secret args only when untainted

#### C_Reputation.SetFactionActive
```lua
C_Reputation.SetFactionActive(factionSortIndex: luaIndex, setActive: bool)
```
Flags: secret args only when untainted

#### C_Reputation.SetLegacyReputationsShown
```lua
C_Reputation.SetLegacyReputationsShown(showLegacyReputations: bool)
```
Flags: secret args only when untainted

#### C_Reputation.SetReputationSortType
```lua
C_Reputation.SetReputationSortType(sortType: ReputationSortType)
```
Flags: secret args only when untainted

#### C_Reputation.SetSelectedFaction
```lua
C_Reputation.SetSelectedFaction(factionSortIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_Reputation.SetWatchedFactionByID
```lua
C_Reputation.SetWatchedFactionByID(factionID: number)
```
Flags: secret args only when untainted

#### C_Reputation.SetWatchedFactionByIndex
```lua
C_Reputation.SetWatchedFactionByIndex(factionSortIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_Reputation.ToggleFactionAtWar
```lua
C_Reputation.ToggleFactionAtWar(factionSortIndex: luaIndex)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `FACTION_STANDING_CHANGED` | factionID, updatedStanding | ✅ | ✅ |  |

## Tables (enums and structures)

### FactionData (Structure)
| Field | Type | Notes |
|---|---|---|
| `factionID` | number |  |
| `name` | cstring |  |
| `description` | cstring |  |
| `reaction` | luaIndex |  |
| `currentReactionThreshold` | number |  |
| `nextReactionThreshold` | number |  |
| `currentStanding` | number |  |
| `atWarWith` | bool |  |
| `canToggleAtWar` | bool |  |
| `isChild` | bool |  |
| `isHeader` | bool |  |
| `isHeaderWithRep` | bool |  |
| `isCollapsed` | bool |  |
| `isWatched` | bool |  |
| `hasBonusRepGain` | bool |  |
| `canSetInactive` | bool |  |
| `isAccountWide` | bool |  |

### ReputationSortType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | ReputationSortType | = 0 |
| `Account` | ReputationSortType | = 1 |
| `Character` | ReputationSortType | = 2 |

