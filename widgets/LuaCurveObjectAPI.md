# LuaCurveObjectAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `AddPoint(pointX, pointY)` |  | ✅ | ✅ |  |
| `ClearPoints()` |  | ✅ | ✅ |  |
| `Copy()` | curve | ✅ | ✅ | never secret |
| `Evaluate(x)` | y | ✅ | ✅ |  |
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
AddPoint(pointX: number, pointY: number)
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
Copy() -> curve: LuaCurveObject
```
Flags: never secret

#### Evaluate
> Returns a calculated 'y' value from the configured curve points.
```lua
Evaluate(x: number) -> y: number
```
Flags: secret args only when untainted

#### GetPoint
> Returns the vector for an individual point index on the curve.
```lua
GetPoint(index: luaIndex) -> point: Vector2DMixin?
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
GetPoints() -> point: vector2[]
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
SetPoints(point: vector2[])
```
Flags: secret args only when untainted

#### SetToDefaults
> Resets all state on the curve, and clears the secret values flag.
```lua
SetToDefaults()
```

