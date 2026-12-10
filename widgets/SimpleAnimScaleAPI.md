# SimpleAnimScaleAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetOrigin()` | point, originX, originY | ✅ | ✅ |  |
| `GetScale()` | scaleX, scaleY | ✅ | ✅ |  |
| `GetScaleFrom()` | scaleX, scaleY | ✅ | ✅ |  |
| `GetScaleTo()` | scaleX, scaleY | ✅ | ✅ |  |
| `SetOrigin(point, originX, originY)` |  | ✅ | ✅ |  |
| `SetScale(scaleX, scaleY)` |  | ✅ | ✅ |  |
| `SetScaleFrom(scaleX, scaleY)` |  | ✅ | ✅ |  |
| `SetScaleTo(scaleX, scaleY)` |  | ✅ | ✅ |  |

### Signatures

#### GetOrigin
```lua
GetOrigin() -> point: FramePoint, originX: number, originY: number
```

#### GetScale
```lua
GetScale() -> scaleX: number, scaleY: number
```

#### GetScaleFrom
```lua
GetScaleFrom() -> scaleX: number, scaleY: number
```

#### GetScaleTo
```lua
GetScaleTo() -> scaleX: number, scaleY: number
```

#### SetOrigin
```lua
SetOrigin(point: FramePoint, originX: number, originY: number)
```
Flags: secret args only when untainted

#### SetScale
```lua
SetScale(scaleX: number, scaleY: number)
```
Flags: secret args only when untainted

#### SetScaleFrom
```lua
SetScaleFrom(scaleX: number, scaleY: number)
```
Flags: secret args only when untainted

#### SetScaleTo
```lua
SetScaleTo(scaleX: number, scaleY: number)
```
Flags: secret args only when untainted

