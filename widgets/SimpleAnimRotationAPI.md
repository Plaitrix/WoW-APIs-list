# SimpleAnimRotationAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetDegrees()` | angle | ✅ | ✅ |  |
| `GetOrigin()` | point, originX, originY | ✅ | ✅ |  |
| `GetRadians()` | angle | ✅ | ✅ |  |
| `SetDegrees(angle)` |  | ✅ | ✅ |  |
| `SetOrigin(point, originX, originY)` |  | ✅ | ✅ |  |
| `SetRadians(angle)` |  | ✅ | ✅ |  |

### Signatures

#### GetDegrees
```lua
GetDegrees() -> angle: number
```

#### GetOrigin
```lua
GetOrigin() -> point: FramePoint, originX: number, originY: number
```

#### GetRadians
```lua
GetRadians() -> angle: number
```

#### SetDegrees
```lua
SetDegrees(angle: number)
```
Flags: secret args only when untainted

#### SetOrigin
```lua
SetOrigin(point: FramePoint, originX: number, originY: number)
```
Flags: secret args only when untainted

#### SetRadians
```lua
SetRadians(angle: number)
```
Flags: secret args only when untainted

