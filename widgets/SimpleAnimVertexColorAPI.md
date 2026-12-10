# SimpleAnimVertexColorAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetEndColor()` | color | ✅ | ✅ |  |
| `GetStartColor()` | color | ✅ | ✅ |  |
| `SetEndColor(color)` |  | ✅ | ✅ | secret args ok |
| `SetStartColor(color)` |  | ✅ | ✅ | secret args ok |

### Signatures

#### GetEndColor
```lua
GetEndColor() -> color: ColorMixin
```

#### GetStartColor
```lua
GetStartColor() -> color: ColorMixin
```

#### SetEndColor
```lua
SetEndColor(color: ColorMixin)
```
Flags: secret args ok

#### SetStartColor
```lua
SetStartColor(color: ColorMixin)
```
Flags: secret args ok

