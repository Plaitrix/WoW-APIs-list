# SimpleAnimRotationAPI (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `GetDegrees()` | angle |  |
| `GetOrigin()` | point, originX, originY |  |
| `GetRadians()` | angle |  |
| `SetDegrees(angle)` |  |  |
| `SetOrigin(point, originX, originY)` |  |  |
| `SetRadians(angle)` |  |  |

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

