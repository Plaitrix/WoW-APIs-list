# SimpleAnimPathAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `CreateControlPoint([name], [templateName], [order])` | point | ✅ | ✅ | no secret args |
| `GetControlPoints()` | points | ✅ | ✅ |  |
| `GetCurveType()` | curveType | ✅ | ✅ |  |
| `GetMaxControlPointOrder()` | maxOrder | ✅ | ✅ |  |
| `SetCurveType(curveType)` |  | ✅ | ✅ |  |

### Signatures

#### CreateControlPoint
```lua
CreateControlPoint(name: cstring?, templateName: cstring?, order: number?) -> point: SimpleControlPoint
```
Flags: no secret args

#### GetControlPoints
```lua
GetControlPoints() -> points: SimpleControlPoint
```

#### GetCurveType
```lua
GetCurveType() -> curveType: CurveType
```

#### GetMaxControlPointOrder
```lua
GetMaxControlPointOrder() -> maxOrder: number
```

#### SetCurveType
```lua
SetCurveType(curveType: CurveType)
```
Flags: secret args only when untainted

