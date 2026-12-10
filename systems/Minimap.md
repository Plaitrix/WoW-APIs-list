# Minimap (`C_Minimap`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Minimap.CanTrackBattlePets()` | CanTrackBattlePets | ✅ | ✅ |  |
| `C_Minimap.ClearAllTracking()` |  | ✅ | ✅ |  |
| `C_Minimap.ClearMinimapInsetInfo(id)` |  | ✅ | ⚠️ differs |  |
| `C_Minimap.GetDefaultTrackingValue(filterType)` | defaultValue | ✅ | ✅ |  |
| `C_Minimap.GetDrawGroundTextures()` | draw | ✅ | ✅ |  |
| `C_Minimap.GetNumQuestPOIWorldEffects()` | worldEffectCount | ✅ | ✅ |  |
| `C_Minimap.GetNumTrackingTypes()` | numTrackingTypes | ✅ | ✅ |  |
| `C_Minimap.GetPOITextureCoords([index])` | textureCoordsX, textureCoordsY, textureCoordsZ, textureCoordsW | ✅ | ✅ |  |
| `C_Minimap.GetTrackingFilter(spellIndex)` | trackingType | ✅ | ✅ |  |
| `C_Minimap.GetTrackingInfo(spellIndex)` | trackingInfo | ✅ | ✅ |  |
| `C_Minimap.GetUiMapID()` | uiMapID | ✅ | ✅ |  |
| `C_Minimap.GetViewRadius()` | yards | ✅ | ✅ |  |
| `C_Minimap.IsFilteredOut(filterType)` | isFiltered | ✅ | ✅ |  |
| `C_Minimap.IsInsideQuestBlob(questID)` | isInside | ✅ | ✅ |  |
| `C_Minimap.IsRotateMinimapIgnored()` | isIgnored | ✅ | ✅ |  |
| `C_Minimap.IsTrackingAccountCompletedQuests()` | IsTrackingAccountCompletedQuests | ✅ | ✅ |  |
| `C_Minimap.IsTrackingBattlePets()` | isTrackingBattlePets | ✅ | ✅ |  |
| `C_Minimap.IsTrackingHiddenQuests()` | isTrackingHiddenQuests | ✅ | ✅ |  |
| `C_Minimap.SetDrawGroundTextures(draw)` |  | ✅ | ✅ |  |
| `C_Minimap.SetIgnoreRotateMinimap(ignore)` |  | ✅ | ✅ |  |
| `C_Minimap.SetMinimapInsetInfo(id, minAngle, maxAngle, scalar, isCircular)` |  | ✅ | ⚠️ differs |  |
| `C_Minimap.SetTracking(index, on)` |  | ✅ | ✅ |  |
| `C_Minimap.ShouldUseHybridMinimap()` | shouldUse | ✅ | ✅ |  |

### Signatures

#### C_Minimap.CanTrackBattlePets
```lua
C_Minimap.CanTrackBattlePets() -> CanTrackBattlePets: bool
```

#### C_Minimap.ClearAllTracking
```lua
C_Minimap.ClearAllTracking()
```

#### C_Minimap.ClearMinimapInsetInfo
```lua
C_Minimap.ClearMinimapInsetInfo(id: cstring)
```
Forever signature differs:
```lua
C_Minimap.ClearMinimapInsetInfo()
```
Flags: secret args only when untainted

#### C_Minimap.GetDefaultTrackingValue
```lua
C_Minimap.GetDefaultTrackingValue(filterType: MinimapTrackingFilter) -> defaultValue: bool
```
Flags: secret args only when untainted

#### C_Minimap.GetDrawGroundTextures
```lua
C_Minimap.GetDrawGroundTextures() -> draw: bool
```

#### C_Minimap.GetNumQuestPOIWorldEffects
```lua
C_Minimap.GetNumQuestPOIWorldEffects() -> worldEffectCount: number
```

#### C_Minimap.GetNumTrackingTypes
```lua
C_Minimap.GetNumTrackingTypes() -> numTrackingTypes: number
```

#### C_Minimap.GetPOITextureCoords
```lua
C_Minimap.GetPOITextureCoords(index: number?) -> textureCoordsX: number, textureCoordsY: number, textureCoordsZ: number, textureCoordsW: number
```
Flags: secret args only when untainted

#### C_Minimap.GetTrackingFilter
```lua
C_Minimap.GetTrackingFilter(spellIndex: luaIndex) -> trackingType: MinimapScriptTrackingFilter
```
Flags: secret args only when untainted

#### C_Minimap.GetTrackingInfo
```lua
C_Minimap.GetTrackingInfo(spellIndex: luaIndex) -> trackingInfo: MinimapScriptTrackingInfo?
```
Flags: secret args only when untainted

#### C_Minimap.GetUiMapID
```lua
C_Minimap.GetUiMapID() -> uiMapID: number?
```

#### C_Minimap.GetViewRadius
```lua
C_Minimap.GetViewRadius() -> yards: number
```

#### C_Minimap.IsFilteredOut
```lua
C_Minimap.IsFilteredOut(filterType: MinimapTrackingFilter) -> isFiltered: bool
```
Flags: secret args only when untainted

#### C_Minimap.IsInsideQuestBlob
```lua
C_Minimap.IsInsideQuestBlob(questID: number) -> isInside: bool
```
Flags: secret args only when untainted

#### C_Minimap.IsRotateMinimapIgnored
```lua
C_Minimap.IsRotateMinimapIgnored() -> isIgnored: bool
```

#### C_Minimap.IsTrackingAccountCompletedQuests
```lua
C_Minimap.IsTrackingAccountCompletedQuests() -> IsTrackingAccountCompletedQuests: bool
```

#### C_Minimap.IsTrackingBattlePets
```lua
C_Minimap.IsTrackingBattlePets() -> isTrackingBattlePets: bool
```

#### C_Minimap.IsTrackingHiddenQuests
```lua
C_Minimap.IsTrackingHiddenQuests() -> isTrackingHiddenQuests: bool
```

#### C_Minimap.SetDrawGroundTextures
```lua
C_Minimap.SetDrawGroundTextures(draw: bool)
```
Flags: secret args only when untainted

#### C_Minimap.SetIgnoreRotateMinimap
```lua
C_Minimap.SetIgnoreRotateMinimap(ignore: bool)
```
Flags: secret args only when untainted

#### C_Minimap.SetMinimapInsetInfo
```lua
C_Minimap.SetMinimapInsetInfo(id: cstring, minAngle: number, maxAngle: number, scalar: number, isCircular: bool)
```
Forever signature differs:
```lua
C_Minimap.SetMinimapInsetInfo(minAngle: number, maxAngle: number, scalar: number)
```
Flags: secret args only when untainted

#### C_Minimap.SetTracking
```lua
C_Minimap.SetTracking(index: luaIndex, on: bool)
```
Flags: secret args only when untainted

#### C_Minimap.ShouldUseHybridMinimap
```lua
C_Minimap.ShouldUseHybridMinimap() -> shouldUse: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `MINIMAP_PING` | unitTarget, y, x | ✅ | ✅ | restricted, callback |
| `MINIMAP_UPDATE_TRACKING` |  | ✅ | ✅ | unique |
| `MINIMAP_UPDATE_ZOOM` |  | ✅ | ✅ | unique |
| `PLAYER_INSIDE_QUEST_BLOB_STATE_CHANGED` | questID, isInside | ✅ | ✅ |  |

## Tables (enums and structures)

### MinimapScriptTrackingFilter (Structure)
| Field | Type | Notes |
|---|---|---|
| `spellID` | number? |  |
| `filterID` | MinimapTrackingFilter? |  |

### MinimapScriptTrackingInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `texture` | fileID |  |
| `active` | bool |  |
| `type` | cstring |  |
| `subType` | number |  |
| `spellID` | number? |  |

