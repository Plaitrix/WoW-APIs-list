# LuaColorCurveObjectAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `AddPoint(x, y)` |  | ✅ | ✅ |  |
| `ClearPoints()` |  | ✅ | ✅ |  |
| `Copy()` | curve | ✅ | ✅ | never secret |
| `Evaluate(x)` | y | ✅ | ✅ |  |
| `EvaluateUnpacked(x)` | yR, yG, yB, yA | ✅ | ✅ |  |
| `GetPoint(index)` | point | ✅ | ✅ |  |
| `GetPointCount()` | count | ✅ | ✅ |  |
| `GetPoints()` | point | ✅ | ✅ |  |
| `RemovePoint(index)` |  | ✅ | ✅ |  |
| `SetPoints(point)` |  | ✅ | ✅ |  |
| `SetToDefaults()` |  | ✅ | ✅ |  |

### Signatures

#### AddPoint
> Adds a single point to the curve.
```lua
AddPoint(x: number, y: ColorMixin)
```
Flags: secret args only when untainted

#### ClearPoints
> Removes all points from the curve. Evaluating an empty curve always yields a zero value.
```lua
ClearPoints()
```

#### Copy
> Returns a new copy of this curve.
```lua
Copy() -> curve: LuaColorCurveObject
```
Flags: never secret

#### Evaluate
> Returns a calculated color value from the configured curve points.
```lua
Evaluate(x: number) -> y: ColorMixin
```
Flags: secret args only when untainted

#### EvaluateUnpacked
> Returns an unpacked calculated color value from the configured curve points.
```lua
EvaluateUnpacked(x: number) -> yR: number, yG: number, yB: number, yA: number
```
Flags: secret args only when untainted

#### GetPoint
> Returns the vector for an individual point index on the curve.
```lua
GetPoint(index: luaIndex) -> point: LuaColorCurvePoint?
```
Flags: secret args only when untainted

#### GetPointCount
> Returns the total number of points on the curve.
```lua
GetPointCount() -> count: size
```

#### GetPoints
> Returns the vectors for all points on the curve.
```lua
GetPoints() -> point: LuaColorCurvePoint[]
```

#### RemovePoint
> Removes a single point from the curve. Raises an error if the supplied point index is out of range.
```lua
RemovePoint(index: luaIndex)
```
Flags: secret args only when untainted

#### SetPoints
> Replaces all points on the curve.
```lua
SetPoints(point: LuaColorCurvePoint[])
```
Flags: secret args only when untainted

#### SetToDefaults
> Resets all state on the curve, and clears the secret values flag.
```lua
SetToDefaults()
```

## Tables (enums and structures)

### LuaColorCurvePoint (Structure)
| Field | Type | Notes |
|---|---|---|
| `x` | number |  |
| `y` | ColorMixin |  |

