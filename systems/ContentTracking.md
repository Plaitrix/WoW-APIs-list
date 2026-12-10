# ContentTracking (`C_ContentTracking`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ContentTracking.GetBestMapForTrackable(trackableType, trackableID, ignoreWaypoint)` | result, mapID | ✅ | ✅ |  |
| `C_ContentTracking.GetCollectableSourceTrackingEnabled()` | isEnabled | ✅ | ✅ |  |
| `C_ContentTracking.GetCollectableSourceTypes()` | collectableSourceTypes | ✅ | ✅ |  |
| `C_ContentTracking.GetCurrentTrackingTarget(type, id)` | targetType, targetID | ✅ | ✅ |  |
| `C_ContentTracking.GetEncounterTrackingInfo(journalEncounterID)` | trackingInfo | ✅ | ✅ |  |
| `C_ContentTracking.GetNextWaypointForTrackable(trackableType, trackableID, uiMapID)` | result, mapInfo | ✅ | ✅ |  |
| `C_ContentTracking.GetObjectiveText(targetType, targetID, includeHyperlinks)` | objectiveText | ✅ | ✅ |  |
| `C_ContentTracking.GetTitle(trackableType, trackableID)` | title | ✅ | ✅ |  |
| `C_ContentTracking.GetTrackablesOnMap(trackableType, uiMapID)` | result, trackableMapInfos | ✅ | ✅ |  |
| `C_ContentTracking.GetTrackedIDs(trackableType)` | entryIDs | ✅ | ✅ |  |
| `C_ContentTracking.GetVendorTrackingInfo(collectableEntryID)` | vendorTrackingInfo | ✅ | ✅ |  |
| `C_ContentTracking.GetWaypointText(trackableType, trackableID)` | waypointText | ✅ | ✅ |  |
| `C_ContentTracking.IsNavigable(trackableType, trackableID)` | result, isNavigable | ✅ | ✅ |  |
| `C_ContentTracking.IsTrackable(type, id)` | isTrackable | ✅ | ✅ |  |
| `C_ContentTracking.IsTracking(type, id)` | isTracking | ✅ | ✅ |  |
| `C_ContentTracking.StartTracking(type, id)` | error | ✅ | ✅ |  |
| `C_ContentTracking.StopTracking(type, id, stopType)` |  | ✅ | ✅ |  |
| `C_ContentTracking.ToggleTracking(type, id, stopType)` | error | ✅ | ✅ |  |

### Signatures

#### C_ContentTracking.GetBestMapForTrackable
```lua
C_ContentTracking.GetBestMapForTrackable(trackableType: ContentTrackingType, trackableID: number, ignoreWaypoint: bool) -> result: ContentTrackingResult, mapID: number?
```
Flags: secret args only when untainted

#### C_ContentTracking.GetCollectableSourceTrackingEnabled
```lua
C_ContentTracking.GetCollectableSourceTrackingEnabled() -> isEnabled: bool
```

#### C_ContentTracking.GetCollectableSourceTypes
```lua
C_ContentTracking.GetCollectableSourceTypes() -> collectableSourceTypes: ContentTrackingType[]
```

#### C_ContentTracking.GetCurrentTrackingTarget
```lua
C_ContentTracking.GetCurrentTrackingTarget(type: ContentTrackingType, id: number) -> targetType: ContentTrackingTargetType, targetID: number
```
Flags: secret args only when untainted

#### C_ContentTracking.GetEncounterTrackingInfo
```lua
C_ContentTracking.GetEncounterTrackingInfo(journalEncounterID: number) -> trackingInfo: EncounterTrackingInfo
```
Flags: secret args only when untainted

#### C_ContentTracking.GetNextWaypointForTrackable
```lua
C_ContentTracking.GetNextWaypointForTrackable(trackableType: ContentTrackingType, trackableID: number, uiMapID: number) -> result: ContentTrackingResult, mapInfo: ContentTrackingMapInfo?
```
Flags: secret args only when untainted

#### C_ContentTracking.GetObjectiveText
```lua
C_ContentTracking.GetObjectiveText(targetType: ContentTrackingTargetType, targetID: number, includeHyperlinks: bool) -> objectiveText: string
```
Flags: secret args only when untainted

#### C_ContentTracking.GetTitle
```lua
C_ContentTracking.GetTitle(trackableType: ContentTrackingType, trackableID: number) -> title: string
```
Flags: secret args only when untainted

#### C_ContentTracking.GetTrackablesOnMap
```lua
C_ContentTracking.GetTrackablesOnMap(trackableType: ContentTrackingType, uiMapID: number) -> result: ContentTrackingResult, trackableMapInfos: ContentTrackingMapInfo[]
```
Flags: secret args only when untainted

#### C_ContentTracking.GetTrackedIDs
```lua
C_ContentTracking.GetTrackedIDs(trackableType: ContentTrackingType) -> entryIDs: number[]
```
Flags: secret args only when untainted

#### C_ContentTracking.GetVendorTrackingInfo
```lua
C_ContentTracking.GetVendorTrackingInfo(collectableEntryID: number) -> vendorTrackingInfo: VendorTrackingInfo
```
Flags: secret args only when untainted

#### C_ContentTracking.GetWaypointText
```lua
C_ContentTracking.GetWaypointText(trackableType: ContentTrackingType, trackableID: number) -> waypointText: string
```
Flags: secret args only when untainted

#### C_ContentTracking.IsNavigable
> If successful, returns if the trackable is either on your current map, or if we're able to determine a route to that map from your location via waypoints.
```lua
C_ContentTracking.IsNavigable(trackableType: ContentTrackingType, trackableID: number) -> result: ContentTrackingResult, isNavigable: bool
```
Flags: secret args only when untainted

#### C_ContentTracking.IsTrackable
```lua
C_ContentTracking.IsTrackable(type: ContentTrackingType, id: number) -> isTrackable: bool
```
Flags: secret args only when untainted

#### C_ContentTracking.IsTracking
```lua
C_ContentTracking.IsTracking(type: ContentTrackingType, id: number) -> isTracking: bool
```
Flags: secret args only when untainted

#### C_ContentTracking.StartTracking
```lua
C_ContentTracking.StartTracking(type: ContentTrackingType, id: number) -> error: ContentTrackingError?
```
Flags: secret args only when untainted

#### C_ContentTracking.StopTracking
```lua
C_ContentTracking.StopTracking(type: ContentTrackingType, id: number, stopType: ContentTrackingStopType)
```
Flags: secret args only when untainted

#### C_ContentTracking.ToggleTracking
```lua
C_ContentTracking.ToggleTracking(type: ContentTrackingType, id: number, stopType: ContentTrackingStopType) -> error: ContentTrackingError?
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `CONTENT_TRACKING_IS_ENABLED_UPDATE` | isEnabled | ✅ | ✅ |  |
| `CONTENT_TRACKING_LIST_UPDATE` |  | ✅ | ✅ |  |
| `CONTENT_TRACKING_UPDATE` | type, id, isTracked | ✅ | ✅ |  |
| `TRACKABLE_INFO_UPDATE` | type, id | ✅ | ✅ |  |
| `TRACKING_TARGET_INFO_UPDATE` | targetType, targetID | ✅ | ✅ |  |

