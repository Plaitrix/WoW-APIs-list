# SimpleLineAPI (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `ClearAllPoints()` |  | protected |
| `GetEndPoint()` | relativePoint, relativeTo, offsetX, offsetY |  |
| `GetHitRectThickness()` | thickness |  |
| `GetStartPoint()` | relativePoint, relativeTo, offsetX, offsetY |  |
| `GetThickness()` | thickness |  |
| `SetEndPoint(relativePoint, relativeTo, offsetX, offsetY)` |  |  |
| `SetHitRectThickness(thickness)` |  |  |
| `SetStartPoint(relativePoint, relativeTo, offsetX, offsetY)` |  |  |
| `SetThickness(thickness)` |  |  |

### Signatures

#### ClearAllPoints
```lua
ClearAllPoints()
```
Flags: protected

#### GetEndPoint
```lua
GetEndPoint() -> relativePoint: FramePoint, relativeTo: ScriptRegion, offsetX: uiUnit, offsetY: uiUnit
```

#### GetHitRectThickness
```lua
GetHitRectThickness() -> thickness: uiUnit
```

#### GetStartPoint
```lua
GetStartPoint() -> relativePoint: FramePoint, relativeTo: ScriptRegion, offsetX: uiUnit, offsetY: uiUnit
```

#### GetThickness
```lua
GetThickness() -> thickness: uiUnit
```

#### SetEndPoint
```lua
SetEndPoint(relativePoint: FramePoint, relativeTo: ScriptRegion, offsetX: uiUnit, offsetY: uiUnit)
```
Flags: secret args only when untainted

#### SetHitRectThickness
```lua
SetHitRectThickness(thickness: uiUnit)
```
Flags: secret args only when untainted

#### SetStartPoint
```lua
SetStartPoint(relativePoint: FramePoint, relativeTo: ScriptRegion, offsetX: uiUnit, offsetY: uiUnit)
```
Flags: secret args only when untainted

#### SetThickness
```lua
SetThickness(thickness: uiUnit)
```
Flags: secret args only when untainted

