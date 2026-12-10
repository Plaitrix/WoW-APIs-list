# GossipInfo (`C_GossipInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_GossipInfo.CloseGossip()` |  | ✅ | ✅ |  |
| `C_GossipInfo.ForceGossip()` | forceGossip | ✅ | ✅ |  |
| `C_GossipInfo.GetActiveQuests()` | info | ✅ | ✅ |  |
| `C_GossipInfo.GetAvailableQuests()` | info | ✅ | ✅ |  |
| `C_GossipInfo.GetCompletedOptionDescriptionString()` | description | ✅ | ✅ |  |
| `C_GossipInfo.GetCustomGossipDescriptionString()` | description | ✅ | ✅ |  |
| `C_GossipInfo.GetFriendshipReputation(friendshipFactionID)` | reputationInfo | ✅ | ✅ |  |
| `C_GossipInfo.GetFriendshipReputationRanks(friendshipFactionID)` | rankInfo | ✅ | ✅ |  |
| `C_GossipInfo.GetNumActiveQuests()` | numQuests | ✅ | ✅ |  |
| `C_GossipInfo.GetNumAvailableQuests()` | numQuests | ✅ | ✅ |  |
| `C_GossipInfo.GetOptionUIWidgetSetsAndTypesByOptionID(gossipOptionID)` | gossipOptionUIWidgetSetsAndTypes | ✅ | ✅ |  |
| `C_GossipInfo.GetOptions()` | info | ✅ | ✅ |  |
| `C_GossipInfo.GetPoiForUiMapID(uiMapID)` | gossipPoiID | ✅ | ✅ |  |
| `C_GossipInfo.GetPoiInfo(uiMapID, gossipPoiID)` | gossipPoiInfo | ✅ | ✅ |  |
| `C_GossipInfo.GetText()` | gossipText | ✅ | ✅ |  |
| `C_GossipInfo.RefreshOptions()` |  | ✅ | ✅ |  |
| `C_GossipInfo.SelectActiveQuest(optionID)` |  | ✅ | ✅ |  |
| `C_GossipInfo.SelectAvailableQuest(optionID)` |  | ✅ | ✅ |  |
| `C_GossipInfo.SelectOption(optionID, [text], [confirmed])` |  | ✅ | ✅ |  |
| `C_GossipInfo.SelectOptionByIndex(optionID, [text], [confirmed])` |  | ✅ | ✅ |  |

### Signatures

#### C_GossipInfo.CloseGossip
```lua
C_GossipInfo.CloseGossip()
```

#### C_GossipInfo.ForceGossip
```lua
C_GossipInfo.ForceGossip() -> forceGossip: bool
```

#### C_GossipInfo.GetActiveQuests
```lua
C_GossipInfo.GetActiveQuests() -> info: GossipQuestUIInfo[]
```

#### C_GossipInfo.GetAvailableQuests
```lua
C_GossipInfo.GetAvailableQuests() -> info: GossipQuestUIInfo[]
```

#### C_GossipInfo.GetCompletedOptionDescriptionString
```lua
C_GossipInfo.GetCompletedOptionDescriptionString() -> description: string?
```

#### C_GossipInfo.GetCustomGossipDescriptionString
```lua
C_GossipInfo.GetCustomGossipDescriptionString() -> description: string?
```

#### C_GossipInfo.GetFriendshipReputation
```lua
C_GossipInfo.GetFriendshipReputation(friendshipFactionID: number) -> reputationInfo: FriendshipReputationInfo
```
Flags: secret args only when untainted

#### C_GossipInfo.GetFriendshipReputationRanks
```lua
C_GossipInfo.GetFriendshipReputationRanks(friendshipFactionID: number) -> rankInfo: FriendshipReputationRankInfo
```
Flags: secret args only when untainted

#### C_GossipInfo.GetNumActiveQuests
```lua
C_GossipInfo.GetNumActiveQuests() -> numQuests: number
```

#### C_GossipInfo.GetNumAvailableQuests
```lua
C_GossipInfo.GetNumAvailableQuests() -> numQuests: number
```

#### C_GossipInfo.GetOptionUIWidgetSetsAndTypesByOptionID
```lua
C_GossipInfo.GetOptionUIWidgetSetsAndTypesByOptionID(gossipOptionID: number) -> gossipOptionUIWidgetSetsAndTypes: GossipOptionUIWidgetSetAndType[]?
```
Flags: secret args only when untainted

#### C_GossipInfo.GetOptions
```lua
C_GossipInfo.GetOptions() -> info: GossipOptionUIInfo[]
```

#### C_GossipInfo.GetPoiForUiMapID
```lua
C_GossipInfo.GetPoiForUiMapID(uiMapID: number) -> gossipPoiID: number?
```
Flags: secret args only when untainted

#### C_GossipInfo.GetPoiInfo
```lua
C_GossipInfo.GetPoiInfo(uiMapID: number, gossipPoiID: number) -> gossipPoiInfo: GossipPoiInfo?
```
Flags: secret args only when untainted

#### C_GossipInfo.GetText
```lua
C_GossipInfo.GetText() -> gossipText: cstring
```

#### C_GossipInfo.RefreshOptions
```lua
C_GossipInfo.RefreshOptions()
```

#### C_GossipInfo.SelectActiveQuest
```lua
C_GossipInfo.SelectActiveQuest(optionID: number)
```
Flags: secret args only when untainted

#### C_GossipInfo.SelectAvailableQuest
```lua
C_GossipInfo.SelectAvailableQuest(optionID: number)
```
Flags: secret args only when untainted

#### C_GossipInfo.SelectOption
```lua
C_GossipInfo.SelectOption(optionID: number, text: cstring?, confirmed: bool?)
```
Flags: secret args only when untainted

#### C_GossipInfo.SelectOptionByIndex
```lua
C_GossipInfo.SelectOptionByIndex(optionID: number, text: cstring?, confirmed: bool?)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `DYNAMIC_GOSSIP_POI_UPDATED` |  | ✅ | ✅ | unique |
| `GOSSIP_CLOSED` | interactionIsContinuing | ✅ | ✅ |  |
| `GOSSIP_CONFIRM` | gossipID, text, cost | ✅ | ✅ |  |
| `GOSSIP_CONFIRM_CANCEL` |  | ✅ | ✅ |  |
| `GOSSIP_ENTER_CODE` | gossipID | ✅ | ✅ |  |
| `GOSSIP_OPTIONS_REFRESHED` |  | ✅ | ✅ |  |
| `GOSSIP_SHOW` | uiTextureKit | ✅ | ✅ |  |

## Tables (enums and structures)

### FriendshipReputationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `friendshipFactionID` | number |  |
| `standing` | number |  |
| `maxRep` | number |  |
| `name` | string? |  |
| `text` | string |  |
| `texture` | number |  |
| `reaction` | string |  |
| `reactionThreshold` | number |  |
| `nextThreshold` | number? |  |
| `reversedColor` | bool |  |
| `overrideColor` | number? |  |

### FriendshipReputationRankInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `currentLevel` | number |  |
| `maxLevel` | number |  |

### GossipOptionRewardInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | number |  |
| `quantity` | number |  |
| `rewardType` | GossipOptionRewardType |  |
| `context` | ItemCreationContext |  |

### GossipOptionRewardType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Item` | GossipOptionRewardType | = 0 |
| `Currency` | GossipOptionRewardType | = 1 |

### GossipOptionStatus (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Available` | GossipOptionStatus | = 0 |
| `Unavailable` | GossipOptionStatus | = 1 |
| `Locked` | GossipOptionStatus | = 2 |
| `AlreadyComplete` | GossipOptionStatus | = 3 |

### GossipOptionUIInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `gossipOptionID` | number? |  |
| `name` | string |  |
| `icon` | fileID |  |
| `rewards` | GossipOptionRewardInfo[] |  |
| `status` | GossipOptionStatus |  |
| `spellID` | number? |  |
| `flags` | number |  |
| `overrideIconID` | fileID? |  |
| `selectOptionWhenOnlyOption` | bool |  |
| `orderIndex` | number |  |
| `failureDescription` | string? |  |

### GossipOptionUIWidgetSetAndType (Structure)
| Field | Type | Notes |
|---|---|---|
| `widgetType` | number |  |
| `uiWidgetSetID` | number |  |

### GossipOptionUIWidgetSetTypes (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Modifiers` | GossipOptionUIWidgetSetTypes | = 0 |
| `Background` | GossipOptionUIWidgetSetTypes | = 1 |

### GossipPoiInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `textureIndex` | number |  |
| `position` | Vector2DMixin |  |
| `inBattleMap` | bool |  |

### GossipQuestUIInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `title` | string |  |
| `questLevel` | number |  |
| `isTrivial` | bool |  |
| `frequency` | number? |  |
| `repeatable` | bool? |  |
| `isComplete` | bool? |  |
| `isLegendary` | bool |  |
| `isIgnored` | bool |  |
| `questID` | number |  |
| `isImportant` | bool |  |
| `isMeta` | bool |  |
| `questInfoID` | number |  |

