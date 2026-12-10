# SimpleScriptRegionResizingAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `AdjustPointsOffset(x, y)` |  | ✅ | ✅ | protected |
| `ClearAllPoints()` |  | ✅ | ✅ | protected |
| `ClearPoint(point)` |  | ✅ | ✅ | protected |
| `ClearPointsOffset()` |  | ✅ | ✅ | protected |
| `GetNumPoints()` | numPoints | ✅ | ✅ |  |
| `GetPoint(anchorIndex, resolveCollapsed)` | point, relativeTo, relativePoint, offsetX, offsetY | ✅ | ✅ |  |
| `GetPointByName(point, resolveCollapsed)` | point, relativeTo, relativePoint, offsetX, offsetY | ✅ | ✅ |  |
| `SetAllPoints(relativeTo, doResize)` |  | ✅ | ✅ | protected |
| `SetHeight(height)` |  | ✅ | ✅ | protected |
| `SetPoint(point, relativeTo, relativePoint, offsetX, offsetY)` |  | ✅ | ✅ | protected |
| `SetPointsOffset(x, y)` |  | ✅ | ✅ | protected |
| `SetSize(x, y)` |  | ✅ | ✅ | protected |
| `SetWidth(width)` |  | ✅ | ✅ | protected |

### Signatures

#### AdjustPointsOffset
```lua
AdjustPointsOffset(x: uiUnit, y: uiUnit)
```
Flags: protected, secret args only when untainted

#### ClearAllPoints
> Clears all points and immediately invalidates the rect. (Prior to 11.2.0, this would only invalidate rect immediately for AnchoringRestricted regions.)
```lua
ClearAllPoints()
```
Flags: protected

#### ClearPoint
```lua
ClearPoint(point: FramePoint)
```
Flags: protected, secret args only when untainted

#### ClearPointsOffset
```lua
ClearPointsOffset()
```
Flags: protected

#### GetNumPoints
```lua
GetNumPoints() -> numPoints: number
```

#### GetPoint
```lua
GetPoint(anchorIndex: luaIndex, resolveCollapsed: bool) -> point: FramePoint, relativeTo: ScriptRegion, relativePoint: FramePoint, offsetX: uiUnit, offsetY: uiUnit
```
Flags: secret args only when untainted

#### GetPointByName
```lua
GetPointByName(point: FramePoint, resolveCollapsed: bool) -> point: FramePoint, relativeTo: ScriptRegion, relativePoint: FramePoint, offsetX: uiUnit, offsetY: uiUnit
```
Flags: secret args only when untainted

#### SetAllPoints
```lua
SetAllPoints(relativeTo: ScriptRegion, doResize: bool)
```
Flags: protected, secret args only when untainted

#### SetHeight
```lua
SetHeight(height: uiUnit)
```
Flags: protected, secret args only when untainted

#### SetPoint
```lua
SetPoint(point: FramePoint, relativeTo: ScriptRegion, relativePoint: FramePoint, offsetX: uiUnit, offsetY: uiUnit)
```
Flags: protected, secret args only when untainted

#### SetPointsOffset
```lua
SetPointsOffset(x: uiUnit, y: uiUnit)
```
Flags: protected, secret args only when untainted

#### SetSize
```lua
SetSize(x: uiUnit, y: uiUnit)
```
Flags: protected, secret args only when untainted

#### SetWidth
```lua
SetWidth(width: uiUnit)
```
Flags: protected, secret args only when untainted

