# DelvesUI (`C_DelvesUI`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_DelvesUI.GetActiveDelveTier()` | tierInfo | ✅ | ✅ |  |
| `C_DelvesUI.GetActiveTieredEntranceProgress()` | progress | ✅ | ❌ |  |
| `C_DelvesUI.GetCompanionInfoForActivePlayer()` | playerCompanionInfoID | ✅ | ✅ |  |
| `C_DelvesUI.GetCreatureDisplayInfoForCompanion([companionID])` | creatureDisplayInfoID | ✅ | ✅ |  |
| `C_DelvesUI.GetCurioLink(spellID, rarity)` | curioLink | ✅ | ✅ | secret args ok |
| `C_DelvesUI.GetCurioNodeForCompanion(curioType, [companionID])` | nodeID | ✅ | ✅ |  |
| `C_DelvesUI.GetCurioRarityByTraitCondAccountElementID(traitCondAccountElementID)` | rarity | ✅ | ✅ |  |
| `C_DelvesUI.GetCurrentDelvesSeasonNumber()` | seasonNumber | ✅ | ✅ |  |
| `C_DelvesUI.GetDelveEntranceBackgroundWidgetSetID()` | backgroundWidgetSetID | ✅ | ✅ |  |
| `C_DelvesUI.GetDelveEntranceDescriptionString()` | description | ✅ | ✅ |  |
| `C_DelvesUI.GetDelveEntranceHeaderString()` | header | ✅ | ✅ |  |
| `C_DelvesUI.GetDelveEntranceMapID()` | mapID | ✅ | ✅ |  |
| `C_DelvesUI.GetDelveEntranceTiers()` | levelInfo | ✅ | ✅ |  |
| `C_DelvesUI.GetDelveEntranceTitleString()` | title | ✅ | ✅ |  |
| `C_DelvesUI.GetDelvesAffixSpellsForSeason()` | affixSpellIDs | ✅ | ✅ |  |
| `C_DelvesUI.GetDelvesFactionForSeason()` | factionID | ✅ | ✅ |  |
| `C_DelvesUI.GetDelvesMinRequiredLevel()` | minRequiredLevel | ✅ | ✅ |  |
| `C_DelvesUI.GetFactionForCompanion([companionID])` | factionID | ✅ | ✅ |  |
| `C_DelvesUI.GetFlavorNodeForCompanion([companionID])` | nodeID | ✅ | ✅ |  |
| `C_DelvesUI.GetFlavorNodeNameForCompanion([companionID])` | name | ✅ | ✅ |  |
| `C_DelvesUI.GetLockedTextForCompanion([companionID])` | text | ✅ | ✅ |  |
| `C_DelvesUI.GetModelSceneForCompanion([companionID])` | modelSceneID | ✅ | ✅ |  |
| `C_DelvesUI.GetPlayerCompanionPDEID([companionID])` | pdeID | ✅ | ✅ |  |
| `C_DelvesUI.GetRoleNodeForCompanion([companionID])` | nodeID | ✅ | ✅ |  |
| `C_DelvesUI.GetRoleSubtreeForCompanion(roleType, [companionID])` | subTreeID | ✅ | ✅ |  |
| `C_DelvesUI.GetTieredEntranceOptionalAffixTraitTreeID()` | treeID | ✅ | ✅ |  |
| `C_DelvesUI.GetTieredEntrancePDEID()` | pdeID | ✅ | ✅ |  |
| `C_DelvesUI.GetTieredEntranceType()` | entranceType | ✅ | ✅ |  |
| `C_DelvesUI.GetTraitTreeForCompanion([companionID])` | treeID | ✅ | ✅ |  |
| `C_DelvesUI.GetUnseenCuriosBySlotType(slotType, ownedCurioNodeIDs)` | unseenCurioNodeIDs | ✅ | ✅ |  |
| `C_DelvesUI.GetWorldTierDifficultyForActivePlayer()` | difficulty | ✅ | ✅ |  |
| `C_DelvesUI.HasActiveDelve()` | result | ✅ | ✅ |  |
| `C_DelvesUI.HasActiveLFGLair()` | result | ✅ | ✅ |  |
| `C_DelvesUI.HasActiveLair()` | result | ✅ | ✅ |  |
| `C_DelvesUI.HasActiveTale()` | result | ✅ | ❌ |  |
| `C_DelvesUI.IsDelveEntranceTierEnabled(tier)` | isEnabled, failureReason | ✅ | ✅ |  |
| `C_DelvesUI.IsEligibleForActiveDelveRewards(unit)` | result | ✅ | ✅ |  |
| `C_DelvesUI.IsInLair()` | result | ✅ | ✅ |  |
| `C_DelvesUI.IsPartyLeaderInTaleInstance()` | result | ✅ | ❌ |  |
| `C_DelvesUI.IsTraitTreeForCompanion(traitTreeID)` | isForCompanion | ✅ | ✅ |  |
| `C_DelvesUI.RequestClearActiveTale()` |  | ✅ | ❌ |  |
| `C_DelvesUI.RequestPartyEligibilityForDelveTiers(mapID)` |  | ✅ | ✅ |  |
| `C_DelvesUI.SaveSeenCuriosBySlotType(slotType, ownedCurioNodeIDs)` |  | ✅ | ✅ |  |
| `C_DelvesUI.SelectDelveEntranceTier(tier)` |  | ✅ | ✅ |  |

### Signatures

#### C_DelvesUI.GetActiveDelveTier
> Returns the entrance tier information for the active Delve (via party data). Assumes only Delves use this type for now.
```lua
C_DelvesUI.GetActiveDelveTier() -> tierInfo: TieredEntranceTierInfo
```

#### C_DelvesUI.GetActiveTieredEntranceProgress
> Returns the configured tracking quest progress for the active tiered entrance.
```lua
C_DelvesUI.GetActiveTieredEntranceProgress() -> progress: TieredEntranceProgressInfo[]
```
Not in Forever.

#### C_DelvesUI.GetCompanionInfoForActivePlayer
```lua
C_DelvesUI.GetCompanionInfoForActivePlayer() -> playerCompanionInfoID: number
```

#### C_DelvesUI.GetCreatureDisplayInfoForCompanion
```lua
C_DelvesUI.GetCreatureDisplayInfoForCompanion(companionID: number?) -> creatureDisplayInfoID: number
```
Flags: secret args only when untainted

#### C_DelvesUI.GetCurioLink
> Given the spell ID for an owned curio and its rarity, return a spell link style hyperlink for the curio spell, since they aren't items when learned
```lua
C_DelvesUI.GetCurioLink(spellID: SpellIdentifier, rarity: CurioRarity) -> curioLink: cstring
```
Flags: secret args ok

#### C_DelvesUI.GetCurioNodeForCompanion
```lua
C_DelvesUI.GetCurioNodeForCompanion(curioType: CurioType, companionID: number?) -> nodeID: number
```
Flags: secret args only when untainted

#### C_DelvesUI.GetCurioRarityByTraitCondAccountElementID
```lua
C_DelvesUI.GetCurioRarityByTraitCondAccountElementID(traitCondAccountElementID: number) -> rarity: CurioRarity
```
Flags: secret args only when untainted

#### C_DelvesUI.GetCurrentDelvesSeasonNumber
```lua
C_DelvesUI.GetCurrentDelvesSeasonNumber() -> seasonNumber: number
```

#### C_DelvesUI.GetDelveEntranceBackgroundWidgetSetID
```lua
C_DelvesUI.GetDelveEntranceBackgroundWidgetSetID() -> backgroundWidgetSetID: number
```

#### C_DelvesUI.GetDelveEntranceDescriptionString
```lua
C_DelvesUI.GetDelveEntranceDescriptionString() -> description: string?
```

#### C_DelvesUI.GetDelveEntranceHeaderString
```lua
C_DelvesUI.GetDelveEntranceHeaderString() -> header: string?
```

#### C_DelvesUI.GetDelveEntranceMapID
```lua
C_DelvesUI.GetDelveEntranceMapID() -> mapID: number
```

#### C_DelvesUI.GetDelveEntranceTiers
```lua
C_DelvesUI.GetDelveEntranceTiers() -> levelInfo: TieredEntranceTierInfo[]
```

#### C_DelvesUI.GetDelveEntranceTitleString
```lua
C_DelvesUI.GetDelveEntranceTitleString() -> title: cstring?
```

#### C_DelvesUI.GetDelvesAffixSpellsForSeason
```lua
C_DelvesUI.GetDelvesAffixSpellsForSeason() -> affixSpellIDs: number[]
```

#### C_DelvesUI.GetDelvesFactionForSeason
```lua
C_DelvesUI.GetDelvesFactionForSeason() -> factionID: number
```

#### C_DelvesUI.GetDelvesMinRequiredLevel
> Players must be at or above the min level + offset to enter Delves. This function returns that min level.
```lua
C_DelvesUI.GetDelvesMinRequiredLevel() -> minRequiredLevel: number?
```

#### C_DelvesUI.GetFactionForCompanion
```lua
C_DelvesUI.GetFactionForCompanion(companionID: number?) -> factionID: number
```
Flags: secret args only when untainted

#### C_DelvesUI.GetFlavorNodeForCompanion
```lua
C_DelvesUI.GetFlavorNodeForCompanion(companionID: number?) -> nodeID: number
```
Flags: secret args only when untainted

#### C_DelvesUI.GetFlavorNodeNameForCompanion
```lua
C_DelvesUI.GetFlavorNodeNameForCompanion(companionID: number?) -> name: cstring
```
Flags: secret args only when untainted

#### C_DelvesUI.GetLockedTextForCompanion
```lua
C_DelvesUI.GetLockedTextForCompanion(companionID: number?) -> text: cstring
```
Flags: secret args only when untainted

#### C_DelvesUI.GetModelSceneForCompanion
```lua
C_DelvesUI.GetModelSceneForCompanion(companionID: number?) -> modelSceneID: number
```
Flags: secret args only when untainted

#### C_DelvesUI.GetPlayerCompanionPDEID
```lua
C_DelvesUI.GetPlayerCompanionPDEID(companionID: number?) -> pdeID: number
```
Flags: secret args only when untainted

#### C_DelvesUI.GetRoleNodeForCompanion
```lua
C_DelvesUI.GetRoleNodeForCompanion(companionID: number?) -> nodeID: number
```
Flags: secret args only when untainted

#### C_DelvesUI.GetRoleSubtreeForCompanion
```lua
C_DelvesUI.GetRoleSubtreeForCompanion(roleType: CompanionRoleType, companionID: number?) -> subTreeID: number
```
Flags: secret args only when untainted

#### C_DelvesUI.GetTieredEntranceOptionalAffixTraitTreeID
```lua
C_DelvesUI.GetTieredEntranceOptionalAffixTraitTreeID() -> treeID: number?
```

#### C_DelvesUI.GetTieredEntrancePDEID
```lua
C_DelvesUI.GetTieredEntrancePDEID() -> pdeID: number
```

#### C_DelvesUI.GetTieredEntranceType
```lua
C_DelvesUI.GetTieredEntranceType() -> entranceType: TieredEntranceType
```

#### C_DelvesUI.GetTraitTreeForCompanion
```lua
C_DelvesUI.GetTraitTreeForCompanion(companionID: number?) -> treeID: number
```
Flags: secret args only when untainted

#### C_DelvesUI.GetUnseenCuriosBySlotType
```lua
C_DelvesUI.GetUnseenCuriosBySlotType(slotType: CompanionConfigSlotTypes, ownedCurioNodeIDs: number[]) -> unseenCurioNodeIDs: number[]
```
Flags: secret args only when untainted

#### C_DelvesUI.GetWorldTierDifficultyForActivePlayer
```lua
C_DelvesUI.GetWorldTierDifficultyForActivePlayer() -> difficulty: WorldTierDifficulty
```

#### C_DelvesUI.HasActiveDelve
```lua
C_DelvesUI.HasActiveDelve() -> result: bool
```

#### C_DelvesUI.HasActiveLFGLair
```lua
C_DelvesUI.HasActiveLFGLair() -> result: bool
```

#### C_DelvesUI.HasActiveLair
```lua
C_DelvesUI.HasActiveLair() -> result: bool
```

#### C_DelvesUI.HasActiveTale
```lua
C_DelvesUI.HasActiveTale() -> result: bool
```
Not in Forever.

#### C_DelvesUI.IsDelveEntranceTierEnabled
```lua
C_DelvesUI.IsDelveEntranceTierEnabled(tier: number) -> isEnabled: bool, failureReason: string?
```
Flags: secret args only when untainted

#### C_DelvesUI.IsEligibleForActiveDelveRewards
```lua
C_DelvesUI.IsEligibleForActiveDelveRewards(unit: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### C_DelvesUI.IsInLair
```lua
C_DelvesUI.IsInLair() -> result: bool
```

#### C_DelvesUI.IsPartyLeaderInTaleInstance
> Gets whether or not the party leader is currently in a tale instance/map.
```lua
C_DelvesUI.IsPartyLeaderInTaleInstance() -> result: bool
```
Not in Forever.

#### C_DelvesUI.IsTraitTreeForCompanion
```lua
C_DelvesUI.IsTraitTreeForCompanion(traitTreeID: number) -> isForCompanion: bool
```
Flags: secret args only when untainted

#### C_DelvesUI.RequestClearActiveTale
```lua
C_DelvesUI.RequestClearActiveTale()
```
Not in Forever.

#### C_DelvesUI.RequestPartyEligibilityForDelveTiers
> Queries private party members to see what level they have unlocked for the Delve. Ineligible members are added to the tooltip of dropdown entries.
```lua
C_DelvesUI.RequestPartyEligibilityForDelveTiers(mapID: number)
```
Flags: secret args only when untainted

#### C_DelvesUI.SaveSeenCuriosBySlotType
```lua
C_DelvesUI.SaveSeenCuriosBySlotType(slotType: CompanionConfigSlotTypes, ownedCurioNodeIDs: number[])
```
Flags: secret args only when untainted

#### C_DelvesUI.SelectDelveEntranceTier
```lua
C_DelvesUI.SelectDelveEntranceTier(tier: number)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ACTIVE_DELVE_DATA_UPDATE` |  | ✅ | ✅ |  |
| `DELVES_ACCOUNT_DATA_ELEMENT_CHANGED` |  | ✅ | ✅ |  |
| `DELVE_ASSIST_ACTION` | data | ✅ | ✅ |  |
| `PARTY_ELIGIBILITY_FOR_DELVE_TIERS_CHANGED` | playerName, maxEligibleLevel | ✅ | ✅ |  |
| `SHOW_DELVES_COMPANION_CONFIGURATION_UI` |  | ✅ | ✅ |  |
| `TALE_RUN_CLEAR_RESULT` | success | ✅ | ❌ |  |
| `WALK_IN_DATA_UPDATE` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### CompanionRoleType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Dps` | CompanionRoleType | = 0 |
| `Heal` | CompanionRoleType | = 1 |
| `Tank` | CompanionRoleType | = 2 |

### CurioType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Combat` | CurioType | = 0 |
| `Utility` | CurioType | = 1 |

### TieredEntranceProgressInfo (Structure)
Retail ✅ · Forever ❌
| Field | Type | Notes |
|---|---|---|
| `questID` | number |  |
| `description` | string |  |
| `completed` | bool |  |

### TieredEntranceRewardInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | number |  |
| `quantity` | number |  |
| `rewardType` | TieredEntranceRewardType |  |
| `context` | ItemCreationContext |  |

### TieredEntranceRewardType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Item` | TieredEntranceRewardType | = 0 |
| `Currency` | TieredEntranceRewardType | = 1 |

### TieredEntranceTierInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `tier` | number |  |
| `suggestedILvl` | number |  |
| `overrideTooltipSpellID` | number |  |
| `unlocked` | bool |  |
| `tierDescription` | string |  |
| `rewards` | TieredEntranceRewardInfo[] |  |
| `modifierUIWidgetSetID` | number |  |
| `lockedReason` | string? |  |
| `queueAsLFG` | bool |  |
| `difficultyID` | number |  |

