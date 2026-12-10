# SimpleAnimRadialProgressAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetFromPercent()` | percent | ✅ | ✅ |  |
| `GetToPercent()` | percent | ✅ | ✅ |  |
| `SetFromPercent(percent)` |  | ✅ | ✅ |  |
| `SetToPercent(percent)` |  | ✅ | ✅ |  |

### Signatures

#### GetFromPercent
```lua
GetFromPercent() -> percent: number
```

#### GetToPercent
```lua
GetToPercent() -> percent: number
```

#### SetFromPercent
```lua
SetFromPercent(percent: number)
```
Flags: secret args only when untainted

#### SetToPercent
```lua
SetToPercent(percent: number)
```
Flags: secret args only when untainted

