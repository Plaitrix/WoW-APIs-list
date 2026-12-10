# InGameNavigation (`C_Navigation`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Navigation.GetDistance()` | distance | ✅ | ✅ |  |
| `C_Navigation.GetFrame()` | frame | ✅ | ✅ |  |
| `C_Navigation.GetNearestPartyMemberToken()` | unitToken | ✅ | ✅ | restricted |
| `C_Navigation.GetNextWaypointForMap(uiMapID)` | x, y, waypointDescription | ✅ | ✅ |  |
| `C_Navigation.GetTargetState()` | state | ✅ | ✅ |  |
| `C_Navigation.HasValidScreenPosition()` | hasValidScreenPosition | ✅ | ✅ |  |
| `C_Navigation.WasClampedToScreen()` | wasClamped | ✅ | ✅ |  |

### Signatures

#### C_Navigation.GetDistance
```lua
C_Navigation.GetDistance() -> distance: number
```

#### C_Navigation.GetFrame
```lua
C_Navigation.GetFrame() -> frame: ScriptRegion?
```

#### C_Navigation.GetNearestPartyMemberToken
```lua
C_Navigation.GetNearestPartyMemberToken() -> unitToken: cstring
```
Flags: restricted

#### C_Navigation.GetNextWaypointForMap
```lua
C_Navigation.GetNextWaypointForMap(uiMapID: number) -> x: number, y: number, waypointDescription: string
```
Flags: secret args only when untainted

#### C_Navigation.GetTargetState
```lua
C_Navigation.GetTargetState() -> state: NavigationState
```

#### C_Navigation.HasValidScreenPosition
```lua
C_Navigation.HasValidScreenPosition() -> hasValidScreenPosition: bool
```

#### C_Navigation.WasClampedToScreen
```lua
C_Navigation.WasClampedToScreen() -> wasClamped: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `NAVIGATION_DESTINATION_REACHED` | isWaypoint | ✅ | ✅ |  |
| `NAVIGATION_FRAME_CREATED` | region | ✅ | ✅ |  |
| `NAVIGATION_FRAME_DESTROYED` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### NavigationState (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Invalid` | NavigationState | = 0 |
| `Occluded` | NavigationState | = 1 |
| `InRange` | NavigationState | = 2 |
| `Disabled` | NavigationState | = 3 |

