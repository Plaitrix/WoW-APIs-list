# SimpleAnimPathAPI (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `CreateControlPoint([name], [templateName], [order])` | point | no secret args |
| `GetControlPoints()` | points |  |
| `GetCurveType()` | curveType |  |
| `GetMaxControlPointOrder()` | maxOrder |  |
| `SetCurveType(curveType)` |  |  |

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

