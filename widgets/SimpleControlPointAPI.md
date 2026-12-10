# SimpleControlPointAPI (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `GetOffset()` | offsetX, offsetY |  |
| `GetOrder()` | order |  |
| `SetOffset(offsetX, offsetY)` |  |  |
| `SetOrder(order)` |  |  |
| `SetParent(parent, [order])` |  |  |

### Signatures

#### GetOffset
```lua
GetOffset() -> offsetX: uiUnit, offsetY: uiUnit
```

#### GetOrder
```lua
GetOrder() -> order: number
```

#### SetOffset
```lua
SetOffset(offsetX: uiUnit, offsetY: uiUnit)
```
Flags: secret args only when untainted

#### SetOrder
```lua
SetOrder(order: number)
```
Flags: secret args only when untainted

#### SetParent
```lua
SetParent(parent: SimplePathAnim, order: number?)
```
Flags: secret args only when untainted

