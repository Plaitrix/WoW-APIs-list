# SimpleControlPointAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetOffset()` | offsetX, offsetY | ✅ | ✅ |  |
| `GetOrder()` | order | ✅ | ✅ |  |
| `SetOffset(offsetX, offsetY)` |  | ✅ | ✅ |  |
| `SetOrder(order)` |  | ✅ | ✅ |  |
| `SetParent(parent, [order])` |  | ✅ | ✅ |  |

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

