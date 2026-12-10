# FrameAPINamePlate (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `CanChangeHitTestPoints()` | canChangeHitTestPoints | ✅ | ✅ |  |
| `ClearAllHitTestPoints()` |  | ✅ | ✅ |  |
| `GetHitTestPoints()` | anchors | ✅ | ✅ |  |
| `SetAllHitTestPoints(relativeTo)` |  | ✅ | ✅ |  |
| `SetHitTestPoints(anchors)` |  | ✅ | ✅ |  |
| `SetStackingBoundsFrame(frame)` |  | ✅ | ✅ |  |

### Signatures

#### CanChangeHitTestPoints
> Returns true if this nameplate permits changes to its hit-test points. Updates are normally blocked for tainted code during combat, except on the tick a unit is first assigned or when untainted code updates hit-test points on the same tick.
```lua
CanChangeHitTestPoints() -> canChangeHitTestPoints: bool
```

#### ClearAllHitTestPoints
> Clears the anchor points that determine where the mouse interacts with the nameplate.
```lua
ClearAllHitTestPoints()
```

#### GetHitTestPoints
> Returns the anchor points that determine where the mouse interacts with the nameplate.
```lua
GetHitTestPoints() -> anchors: AnchorBinding[]
```

#### SetAllHitTestPoints
> Sets the anchor points that determine where the mouse interacts with the nameplate to fully encompass the target region.
```lua
SetAllHitTestPoints(relativeTo: ScriptRegion)
```
Flags: secret args only when untainted

#### SetHitTestPoints
> Sets the anchor points that determine where the mouse interacts with the nameplate.
```lua
SetHitTestPoints(anchors: AnchorBinding[])
```
Flags: secret args only when untainted

#### SetStackingBoundsFrame
```lua
SetStackingBoundsFrame(frame: SimpleFrame)
```
Flags: secret args only when untainted

