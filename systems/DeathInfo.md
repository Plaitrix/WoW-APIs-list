# DeathInfo (`C_DeathInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_DeathInfo.GetCorpseMapPosition(uiMapID)` | position | ✅ | ✅ |  |
| `C_DeathInfo.GetDeathReleasePosition(uiMapID)` | position | ✅ | ✅ |  |
| `C_DeathInfo.GetGraveyardsForMap(uiMapID)` | graveyards | ✅ | ✅ |  |
| `C_DeathInfo.GetSelfResurrectOptions()` | options | ✅ | ✅ |  |
| `C_DeathInfo.UseSelfResurrectOption(optionType, id)` |  | ✅ | ✅ |  |

### Signatures

#### C_DeathInfo.GetCorpseMapPosition
```lua
C_DeathInfo.GetCorpseMapPosition(uiMapID: number) -> position: Vector2DMixin?
```
Flags: secret args only when untainted

#### C_DeathInfo.GetDeathReleasePosition
```lua
C_DeathInfo.GetDeathReleasePosition(uiMapID: number) -> position: Vector2DMixin?
```
Flags: secret args only when untainted

#### C_DeathInfo.GetGraveyardsForMap
```lua
C_DeathInfo.GetGraveyardsForMap(uiMapID: number) -> graveyards: GraveyardMapInfo[]
```
Flags: secret args only when untainted

#### C_DeathInfo.GetSelfResurrectOptions
```lua
C_DeathInfo.GetSelfResurrectOptions() -> options: SelfResurrectOption[]
```

#### C_DeathInfo.UseSelfResurrectOption
```lua
C_DeathInfo.UseSelfResurrectOption(optionType: SelfResurrectOptionType, id: number)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `AREA_SPIRIT_HEALER_IN_RANGE` |  | ✅ | ✅ |  |
| `AREA_SPIRIT_HEALER_OUT_OF_RANGE` |  | ✅ | ✅ |  |
| `CEMETERY_PREFERENCE_UPDATED` |  | ✅ | ✅ |  |
| `CONFIRM_XP_LOSS` |  | ✅ | ✅ |  |
| `CORPSE_IN_INSTANCE` |  | ✅ | ✅ |  |
| `CORPSE_IN_RANGE` |  | ✅ | ✅ |  |
| `CORPSE_OUT_OF_RANGE` |  | ✅ | ✅ |  |
| `PLAYER_ALIVE` |  | ✅ | ✅ |  |
| `PLAYER_DEAD` |  | ✅ | ✅ |  |
| `PLAYER_SKINNED` | hasFreeRepop | ✅ | ✅ |  |
| `PLAYER_UNGHOST` |  | ✅ | ✅ |  |
| `REQUEST_CEMETERY_LIST_RESPONSE` | isGossipTriggered | ✅ | ✅ |  |
| `RESURRECT_REQUEST` | inviter | ✅ | ✅ |  |
| `SELF_RES_SPELL_CHANGED` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### GraveyardMapInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | number |  |
| `position` | Vector2DMixin |  |
| `name` | cstring |  |
| `textureIndex` | number |  |
| `graveyardID` | number |  |
| `isGraveyardSelectable` | bool |  |

### SelfResurrectOption (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `optionType` | SelfResurrectOptionType |  |
| `id` | number |  |
| `canUse` | bool |  |
| `isLimited` | bool |  |
| `priority` | number |  |

### SelfResurrectOptionType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Spell` | SelfResurrectOptionType | = 0 |
| `Item` | SelfResurrectOptionType | = 1 |

