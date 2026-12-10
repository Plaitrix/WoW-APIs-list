# AreaPoiInfo (`C_AreaPoiInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_AreaPoiInfo.GetAreaPOIForMap(uiMapID)` | areaPoiIDs | ✅ | ✅ |  |
| `C_AreaPoiInfo.GetAreaPOIInfo([uiMapID], areaPoiID)` | poiInfo | ✅ | ✅ |  |
| `C_AreaPoiInfo.GetAreaPOISecondsLeft(areaPoiID)` | secondsLeft | ✅ | ✅ |  |
| `C_AreaPoiInfo.GetDelvesForMap(uiMapID)` | areaPoiIDs | ✅ | ✅ |  |
| `C_AreaPoiInfo.GetDragonridingRacesForMap(uiMapID)` | areaPoiIDs | ✅ | ✅ |  |
| `C_AreaPoiInfo.GetEventsForMap(uiMapID)` | areaPoiIDs | ✅ | ✅ |  |
| `C_AreaPoiInfo.GetQuestHubsForMap(uiMapID)` | areaPoiIDs | ✅ | ✅ |  |
| `C_AreaPoiInfo.IsAreaPOITimed(areaPoiID)` | isTimed, hideTimerInTooltip | ✅ | ✅ |  |
| `C_AreaPoiInfo.MarkAreaPOISeen(areaPoiID)` |  | ✅ | ❌ |  |

### Signatures

#### C_AreaPoiInfo.GetAreaPOIForMap
```lua
C_AreaPoiInfo.GetAreaPOIForMap(uiMapID: number) -> areaPoiIDs: number[]
```
Flags: secret args only when untainted

#### C_AreaPoiInfo.GetAreaPOIInfo
```lua
C_AreaPoiInfo.GetAreaPOIInfo(uiMapID: number?, areaPoiID: number) -> poiInfo: AreaPOIInfo
```
Flags: secret args only when untainted

#### C_AreaPoiInfo.GetAreaPOISecondsLeft
> Returns the number of seconds until the POI expires.
```lua
C_AreaPoiInfo.GetAreaPOISecondsLeft(areaPoiID: number) -> secondsLeft: number
```
Flags: secret args only when untainted

#### C_AreaPoiInfo.GetDelvesForMap
> Returns all area POIInfos flagged as delves for the given map.
```lua
C_AreaPoiInfo.GetDelvesForMap(uiMapID: number) -> areaPoiIDs: number[]
```
Flags: secret args only when untainted

#### C_AreaPoiInfo.GetDragonridingRacesForMap
> Returns all area POIInfos flagged as dragonriding races for the given map.
```lua
C_AreaPoiInfo.GetDragonridingRacesForMap(uiMapID: number) -> areaPoiIDs: number[]
```
Flags: secret args only when untainted

#### C_AreaPoiInfo.GetEventsForMap
> Returns all area POIInfos flagged as events for the given map.
```lua
C_AreaPoiInfo.GetEventsForMap(uiMapID: number) -> areaPoiIDs: number[]
```
Flags: secret args only when untainted

#### C_AreaPoiInfo.GetQuestHubsForMap
> Returns all area POIInfos flagged as quest hubs for the given map.
```lua
C_AreaPoiInfo.GetQuestHubsForMap(uiMapID: number) -> areaPoiIDs: number[]
```
Flags: secret args only when untainted

#### C_AreaPoiInfo.IsAreaPOITimed
> This statically determines if the POI is timed, GetAreaPOITimeLeft retrieves the value from the server and may return nothing for long intervals
```lua
C_AreaPoiInfo.IsAreaPOITimed(areaPoiID: number) -> isTimed: bool, hideTimerInTooltip: bool?
```
Flags: secret args only when untainted

#### C_AreaPoiInfo.MarkAreaPOISeen
> Marks the POI's current state as seen, so its unseen icon is no longer shown.
```lua
C_AreaPoiInfo.MarkAreaPOISeen(areaPoiID: number)
```
Not in Forever.
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `AREA_POIS_UPDATED` |  | ✅ | ✅ | unique |

## Tables (enums and structures)

### AreaPOIInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | number |  |
| `position` | Vector2DMixin |  |
| `name` | cstring |  |
| `description` | cstring? |  |
| `linkedUiMapID` | number? |  |
| `textureIndex` | number? |  |
| `tooltipWidgetSet` | number? |  |
| `iconWidgetSet` | number? |  |
| `atlasName` | string? |  |
| `uiTextureKit` | textureKit? |  |
| `shouldGlow` | bool |  |
| `factionID` | number? |  |
| `isPrimaryMapForPOI` | bool |  |
| `isAlwaysOnFlightmap` | bool |  |
| `addPaddingAboveTooltipWidgets` | bool? |  |
| `highlightWorldQuestsOnHover` | bool |  |
| `highlightVignettesOnHover` | bool |  |
| `isCurrentEvent` | bool |  |
| `isSuppressible` | bool |  |
| `isLocked` | bool | default False |
| `hasUnseenGlow` | bool | default False |

