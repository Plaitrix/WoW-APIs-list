# SuperTrackManager (`C_SuperTrack`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_SuperTrack.ClearAllSuperTracked()` |  | ✅ | ✅ |  |
| `C_SuperTrack.ClearSuperTrackedContent()` |  | ✅ | ✅ |  |
| `C_SuperTrack.ClearSuperTrackedMapPin()` |  | ✅ | ✅ |  |
| `C_SuperTrack.GetHighestPrioritySuperTrackingType()` | type | ✅ | ✅ |  |
| `C_SuperTrack.GetSuperTrackedContent()` | trackableType, trackableID | ✅ | ✅ |  |
| `C_SuperTrack.GetSuperTrackedItemName()` | name, description | ✅ | ✅ |  |
| `C_SuperTrack.GetSuperTrackedMapPin()` | type, typeID | ✅ | ✅ |  |
| `C_SuperTrack.GetSuperTrackedQuestID()` | questID | ✅ | ✅ |  |
| `C_SuperTrack.GetSuperTrackedVignette()` | vignetteGUID | ✅ | ✅ |  |
| `C_SuperTrack.IsSuperTrackingAnything()` | isSuperTracking | ✅ | ✅ |  |
| `C_SuperTrack.IsSuperTrackingContent()` | isSuperTracking | ✅ | ✅ |  |
| `C_SuperTrack.IsSuperTrackingCorpse()` | isSuperTracking | ✅ | ✅ |  |
| `C_SuperTrack.IsSuperTrackingMapPin()` | isSuperTracking | ✅ | ✅ |  |
| `C_SuperTrack.IsSuperTrackingQuest()` | isSuperTracking | ✅ | ✅ |  |
| `C_SuperTrack.IsSuperTrackingUserWaypoint()` | isSuperTracking | ✅ | ✅ |  |
| `C_SuperTrack.SetSuperTrackedContent(trackableType, trackableID)` |  | ✅ | ✅ |  |
| `C_SuperTrack.SetSuperTrackedMapPin(type, typeID)` |  | ✅ | ✅ |  |
| `C_SuperTrack.SetSuperTrackedQuestID(questID)` |  | ✅ | ✅ |  |
| `C_SuperTrack.SetSuperTrackedUserWaypoint(superTracked)` |  | ✅ | ✅ |  |
| `C_SuperTrack.SetSuperTrackedVignette(vignetteGUID)` |  | ✅ | ✅ |  |

### Signatures

#### C_SuperTrack.ClearAllSuperTracked
```lua
C_SuperTrack.ClearAllSuperTracked()
```

#### C_SuperTrack.ClearSuperTrackedContent
```lua
C_SuperTrack.ClearSuperTrackedContent()
```

#### C_SuperTrack.ClearSuperTrackedMapPin
```lua
C_SuperTrack.ClearSuperTrackedMapPin()
```

#### C_SuperTrack.GetHighestPrioritySuperTrackingType
```lua
C_SuperTrack.GetHighestPrioritySuperTrackingType() -> type: SuperTrackingType?
```

#### C_SuperTrack.GetSuperTrackedContent
```lua
C_SuperTrack.GetSuperTrackedContent() -> trackableType: ContentTrackingType, trackableID: number
```

#### C_SuperTrack.GetSuperTrackedItemName
```lua
C_SuperTrack.GetSuperTrackedItemName() -> name: string, description: string
```

#### C_SuperTrack.GetSuperTrackedMapPin
```lua
C_SuperTrack.GetSuperTrackedMapPin() -> type: SuperTrackingMapPinType, typeID: number
```

#### C_SuperTrack.GetSuperTrackedQuestID
```lua
C_SuperTrack.GetSuperTrackedQuestID() -> questID: number?
```

#### C_SuperTrack.GetSuperTrackedVignette
```lua
C_SuperTrack.GetSuperTrackedVignette() -> vignetteGUID: WOWGUID?
```

#### C_SuperTrack.IsSuperTrackingAnything
```lua
C_SuperTrack.IsSuperTrackingAnything() -> isSuperTracking: bool
```

#### C_SuperTrack.IsSuperTrackingContent
```lua
C_SuperTrack.IsSuperTrackingContent() -> isSuperTracking: bool
```

#### C_SuperTrack.IsSuperTrackingCorpse
```lua
C_SuperTrack.IsSuperTrackingCorpse() -> isSuperTracking: bool
```

#### C_SuperTrack.IsSuperTrackingMapPin
```lua
C_SuperTrack.IsSuperTrackingMapPin() -> isSuperTracking: bool
```

#### C_SuperTrack.IsSuperTrackingQuest
```lua
C_SuperTrack.IsSuperTrackingQuest() -> isSuperTracking: bool
```

#### C_SuperTrack.IsSuperTrackingUserWaypoint
```lua
C_SuperTrack.IsSuperTrackingUserWaypoint() -> isSuperTracking: bool
```

#### C_SuperTrack.SetSuperTrackedContent
```lua
C_SuperTrack.SetSuperTrackedContent(trackableType: ContentTrackingType, trackableID: number)
```
Flags: secret args only when untainted

#### C_SuperTrack.SetSuperTrackedMapPin
```lua
C_SuperTrack.SetSuperTrackedMapPin(type: SuperTrackingMapPinType, typeID: number)
```
Flags: secret args only when untainted

#### C_SuperTrack.SetSuperTrackedQuestID
```lua
C_SuperTrack.SetSuperTrackedQuestID(questID: number)
```
Flags: secret args only when untainted

#### C_SuperTrack.SetSuperTrackedUserWaypoint
```lua
C_SuperTrack.SetSuperTrackedUserWaypoint(superTracked: bool)
```
Flags: secret args only when untainted

#### C_SuperTrack.SetSuperTrackedVignette
```lua
C_SuperTrack.SetSuperTrackedVignette(vignetteGUID: WOWGUID)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `SUPER_TRACKING_CHANGED` |  | ✅ | ✅ | unique |
| `SUPER_TRACKING_PATH_UPDATED` |  | ✅ | ✅ | unique |

