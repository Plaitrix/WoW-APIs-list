# MapUI (`C_Map`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Map.CanSetUserWaypointOnMap(uiMapID)` | canSet | ✅ | ✅ |  |
| `C_Map.ClearUserWaypoint()` |  | ✅ | ✅ |  |
| `C_Map.CloseWorldMapInteraction()` |  | ✅ | ✅ |  |
| `C_Map.GetAreaInfo(areaID)` | name | ✅ | ✅ |  |
| `C_Map.GetBestMapForUnit(unitToken)` | uiMapID | ✅ | ✅ |  |
| `C_Map.GetBountySetMaps(bountySetID)` | mapIDs | ✅ | ✅ |  |
| `C_Map.GetFallbackWorldMapID()` | uiMapID | ✅ | ✅ |  |
| `C_Map.GetMapArtBackgroundAtlas(uiMapID)` | atlasName | ✅ | ✅ |  |
| `C_Map.GetMapArtHelpTextPosition(uiMapID)` | position | ✅ | ✅ |  |
| `C_Map.GetMapArtID(uiMapID)` | uiMapArtID | ✅ | ✅ |  |
| `C_Map.GetMapArtLayerTextures(uiMapID, layerIndex)` | textures | ✅ | ✅ |  |
| `C_Map.GetMapArtLayers(uiMapID)` | layerInfo | ✅ | ✅ |  |
| `C_Map.GetMapArtZoneTextPosition(uiMapID)` | position | ✅ | ✅ |  |
| `C_Map.GetMapBannersForMap(uiMapID)` | mapBanners | ✅ | ✅ |  |
| `C_Map.GetMapChildrenInfo(uiMapID, [mapType], [allDescendants])` | info | ✅ | ✅ |  |
| `C_Map.GetMapDisplayInfo(uiMapID)` | hideIcons | ✅ | ✅ |  |
| `C_Map.GetMapGroupID(uiMapID)` | uiMapGroupID | ✅ | ✅ |  |
| `C_Map.GetMapGroupMembersInfo(uiMapGroupID)` | info | ✅ | ✅ |  |
| `C_Map.GetMapHighlightInfoAtPosition(uiMapID, x, y)` | fileDataID, atlasID, texturePercentageX, texturePercentageY, textureX, textureY, scrollChildX, scrollChildY | ✅ | ✅ |  |
| `C_Map.GetMapHighlightPulseInfo(uiMapID)` | fileDataID, atlasID, texturePercentageX, texturePercentageY, textureX, textureY, scrollChildX, scrollChildY | ✅ | ✅ |  |
| `C_Map.GetMapInfo(uiMapID)` | info | ✅ | ✅ |  |
| `C_Map.GetMapInfoAtPosition(uiMapID, x, y, [ignoreZoneMapPositionData])` | info | ✅ | ✅ |  |
| `C_Map.GetMapLevels(uiMapID)` | playerMinLevel, playerMaxLevel, petMinLevel, petMaxLevel | ✅ | ✅ |  |
| `C_Map.GetMapLinksForMap(uiMapID)` | mapLinks | ✅ | ✅ |  |
| `C_Map.GetMapPosFromWorldPos(continentID, worldPosition, [overrideUiMapID])` | uiMapID, mapPosition | ✅ | ✅ |  |
| `C_Map.GetMapRectOnMap(uiMapID, topUiMapID)` | minX, maxX, minY, maxY | ✅ | ✅ |  |
| `C_Map.GetMapWorldSize(uiMapID)` | width, height | ✅ | ✅ |  |
| `C_Map.GetPlayerMapPosition(uiMapID, unitToken)` | position | ✅ | ✅ |  |
| `C_Map.GetUserWaypoint()` | point | ✅ | ✅ |  |
| `C_Map.GetUserWaypointFromHyperlink(hyperlink)` | point | ✅ | ✅ |  |
| `C_Map.GetUserWaypointHyperlink()` | hyperlink | ✅ | ✅ |  |
| `C_Map.GetUserWaypointPositionForMap(uiMapID)` | mapPosition | ✅ | ✅ |  |
| `C_Map.GetWorldPosFromMapPos(uiMapID, mapPosition)` | continentID, worldPosition | ✅ | ✅ |  |
| `C_Map.HasUserWaypoint()` | hasUserWaypoint | ✅ | ✅ |  |
| `C_Map.IsCityMap(uiMapID)` | isCityMap | ✅ | ✅ |  |
| `C_Map.IsMapValidForNavBarDropdown(uiMapID)` | isValid | ✅ | ✅ |  |
| `C_Map.MapHasArt(uiMapID)` | hasArt | ✅ | ✅ |  |
| `C_Map.OpenWorldMap([uiMapID])` |  | ✅ | ✅ | restricted |
| `C_Map.RequestPreloadMap(uiMapID)` |  | ✅ | ✅ |  |
| `C_Map.SetUserWaypoint(point)` | wasSet | ✅ | ✅ |  |

### Signatures

#### C_Map.CanSetUserWaypointOnMap
```lua
C_Map.CanSetUserWaypointOnMap(uiMapID: number) -> canSet: bool
```
Flags: secret args only when untainted

#### C_Map.ClearUserWaypoint
```lua
C_Map.ClearUserWaypoint()
```

#### C_Map.CloseWorldMapInteraction
```lua
C_Map.CloseWorldMapInteraction()
```

#### C_Map.GetAreaInfo
```lua
C_Map.GetAreaInfo(areaID: number) -> name: cstring
```
Flags: secret args only when untainted

#### C_Map.GetBestMapForUnit
> Only works for the player and party members.
```lua
C_Map.GetBestMapForUnit(unitToken: UnitToken) -> uiMapID: number?
```
Flags: secret args only when untainted

#### C_Map.GetBountySetMaps
```lua
C_Map.GetBountySetMaps(bountySetID: number) -> mapIDs: number[]
```
Flags: secret args only when untainted

#### C_Map.GetFallbackWorldMapID
```lua
C_Map.GetFallbackWorldMapID() -> uiMapID: number
```

#### C_Map.GetMapArtBackgroundAtlas
```lua
C_Map.GetMapArtBackgroundAtlas(uiMapID: number) -> atlasName: textureAtlas
```
Flags: secret args only when untainted

#### C_Map.GetMapArtHelpTextPosition
```lua
C_Map.GetMapArtHelpTextPosition(uiMapID: number) -> position: MapCanvasPosition
```
Flags: secret args only when untainted

#### C_Map.GetMapArtID
```lua
C_Map.GetMapArtID(uiMapID: number) -> uiMapArtID: number
```
Flags: secret args only when untainted

#### C_Map.GetMapArtLayerTextures
```lua
C_Map.GetMapArtLayerTextures(uiMapID: number, layerIndex: luaIndex) -> textures: fileID[]
```
Flags: secret args only when untainted

#### C_Map.GetMapArtLayers
```lua
C_Map.GetMapArtLayers(uiMapID: number) -> layerInfo: UiMapLayerInfo[]
```
Flags: secret args only when untainted

#### C_Map.GetMapArtZoneTextPosition
```lua
C_Map.GetMapArtZoneTextPosition(uiMapID: number) -> position: MapCanvasPosition
```
Flags: secret args only when untainted

#### C_Map.GetMapBannersForMap
```lua
C_Map.GetMapBannersForMap(uiMapID: number) -> mapBanners: MapBannerInfo[]
```
Flags: secret args only when untainted

#### C_Map.GetMapChildrenInfo
```lua
C_Map.GetMapChildrenInfo(uiMapID: number, mapType: UIMapType?, allDescendants: bool?) -> info: UiMapDetails[]
```
Flags: secret args only when untainted

#### C_Map.GetMapDisplayInfo
```lua
C_Map.GetMapDisplayInfo(uiMapID: number) -> hideIcons: bool
```
Flags: secret args only when untainted

#### C_Map.GetMapGroupID
```lua
C_Map.GetMapGroupID(uiMapID: number) -> uiMapGroupID: number
```
Flags: secret args only when untainted

#### C_Map.GetMapGroupMembersInfo
```lua
C_Map.GetMapGroupMembersInfo(uiMapGroupID: number) -> info: UiMapGroupMemberInfo[]
```
Flags: secret args only when untainted

#### C_Map.GetMapHighlightInfoAtPosition
```lua
C_Map.GetMapHighlightInfoAtPosition(uiMapID: number, x: number, y: number) -> fileDataID: fileID, atlasID: textureAtlas, texturePercentageX: number, texturePercentageY: number, textureX: number, textureY: number, scrollChildX: number, scrollChildY: number
```
Flags: secret args only when untainted

#### C_Map.GetMapHighlightPulseInfo
```lua
C_Map.GetMapHighlightPulseInfo(uiMapID: number) -> fileDataID: fileID, atlasID: textureAtlas, texturePercentageX: number, texturePercentageY: number, textureX: number, textureY: number, scrollChildX: number, scrollChildY: number
```
Flags: secret args only when untainted

#### C_Map.GetMapInfo
```lua
C_Map.GetMapInfo(uiMapID: number) -> info: UiMapDetails
```
Flags: secret args only when untainted

#### C_Map.GetMapInfoAtPosition
```lua
C_Map.GetMapInfoAtPosition(uiMapID: number, x: number, y: number, ignoreZoneMapPositionData: bool?) -> info: UiMapDetails
```
Flags: secret args only when untainted

#### C_Map.GetMapLevels
```lua
C_Map.GetMapLevels(uiMapID: number) -> playerMinLevel: number, playerMaxLevel: number, petMinLevel: number, petMaxLevel: number
```
Flags: secret args only when untainted

#### C_Map.GetMapLinksForMap
```lua
C_Map.GetMapLinksForMap(uiMapID: number) -> mapLinks: MapLinkInfo[]
```
Flags: secret args only when untainted

#### C_Map.GetMapPosFromWorldPos
```lua
C_Map.GetMapPosFromWorldPos(continentID: number, worldPosition: Vector2DMixin, overrideUiMapID: number?) -> uiMapID: number, mapPosition: Vector2DMixin
```
Flags: secret args only when untainted

#### C_Map.GetMapRectOnMap
```lua
C_Map.GetMapRectOnMap(uiMapID: number, topUiMapID: number) -> minX: number, maxX: number, minY: number, maxY: number
```
Flags: secret args only when untainted

#### C_Map.GetMapWorldSize
> Returns the size in yards of the area represented by the map.
```lua
C_Map.GetMapWorldSize(uiMapID: number) -> width: number, height: number
```
Flags: secret args only when untainted

#### C_Map.GetPlayerMapPosition
> Only works for the player and party members.
```lua
C_Map.GetPlayerMapPosition(uiMapID: number, unitToken: UnitToken) -> position: Vector2DMixin?
```
Flags: secret args only when untainted

#### C_Map.GetUserWaypoint
```lua
C_Map.GetUserWaypoint() -> point: UiMapPoint
```

#### C_Map.GetUserWaypointFromHyperlink
```lua
C_Map.GetUserWaypointFromHyperlink(hyperlink: string) -> point: UiMapPoint
```
Flags: secret args only when untainted

#### C_Map.GetUserWaypointHyperlink
```lua
C_Map.GetUserWaypointHyperlink() -> hyperlink: string
```

#### C_Map.GetUserWaypointPositionForMap
```lua
C_Map.GetUserWaypointPositionForMap(uiMapID: number) -> mapPosition: Vector2DMixin
```
Flags: secret args only when untainted

#### C_Map.GetWorldPosFromMapPos
```lua
C_Map.GetWorldPosFromMapPos(uiMapID: number, mapPosition: Vector2DMixin) -> continentID: number, worldPosition: Vector2DMixin
```
Flags: secret args only when untainted

#### C_Map.HasUserWaypoint
```lua
C_Map.HasUserWaypoint() -> hasUserWaypoint: bool
```

#### C_Map.IsCityMap
```lua
C_Map.IsCityMap(uiMapID: number) -> isCityMap: bool
```
Flags: secret args only when untainted

#### C_Map.IsMapValidForNavBarDropdown
```lua
C_Map.IsMapValidForNavBarDropdown(uiMapID: number) -> isValid: bool
```
Flags: secret args only when untainted

#### C_Map.MapHasArt
```lua
C_Map.MapHasArt(uiMapID: number) -> hasArt: bool
```
Flags: secret args only when untainted

#### C_Map.OpenWorldMap
```lua
C_Map.OpenWorldMap(uiMapID: number?)
```
Flags: restricted, secret args only when untainted

#### C_Map.RequestPreloadMap
```lua
C_Map.RequestPreloadMap(uiMapID: number)
```
Flags: secret args only when untainted

#### C_Map.SetUserWaypoint
```lua
C_Map.SetUserWaypoint(point: UiMapPoint) -> wasSet: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `NEW_WMO_CHUNK` |  | ✅ | ✅ |  |
| `PLAYER_MAP_CHANGED` | oldMapID, newMapID | ✅ | ✅ |  |
| `USER_WAYPOINT_UPDATED` |  | ✅ | ✅ |  |
| `WORLD_MAP_OPEN` | uiMapID | ✅ | ✅ |  |
| `ZONE_CHANGED` |  | ✅ | ✅ |  |
| `ZONE_CHANGED_INDOORS` |  | ✅ | ✅ |  |
| `ZONE_CHANGED_NEW_AREA` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### MapBannerInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | number |  |
| `name` | cstring |  |
| `atlasName` | string |  |
| `uiTextureKit` | textureKit? |  |

### MapLinkInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | number |  |
| `position` | Vector2DMixin |  |
| `name` | cstring |  |
| `atlasName` | string |  |
| `linkedUiMapID` | number |  |

### UiMapDetails (Structure)
| Field | Type | Notes |
|---|---|---|
| `mapID` | number |  |
| `name` | cstring |  |
| `mapType` | UIMapType |  |
| `parentMapID` | number |  |
| `flags` | UIMapFlag |  |

### UiMapGroupMemberInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `mapID` | number |  |
| `relativeHeightIndex` | number |  |
| `name` | cstring |  |

### UiMapHighlightInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `fileDataID` | fileID |  |
| `atlasID` | textureAtlas |  |
| `texturePercentageX` | number |  |
| `texturePercentageY` | number |  |
| `textureX` | number |  |
| `textureY` | number |  |
| `scrollChildX` | number |  |
| `scrollChildY` | number |  |

### UiMapLayerInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `layerWidth` | number |  |
| `layerHeight` | number |  |
| `tileWidth` | number |  |
| `tileHeight` | number |  |
| `minScale` | number |  |
| `maxScale` | number |  |
| `additionalZoomSteps` | number |  |

