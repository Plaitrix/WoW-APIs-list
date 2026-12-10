# Camera (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `GetCameraFOVDefaults()` | fieldOfViewDegreesDefault, fieldOfViewDegreesPlayerMin, fieldOfViewDegreesPlayerMax |  |
| `GetUICameraInfo(uiCameraID)` | posX, posY, posZ, lookAtX, lookAtY, lookAtZ, animID, animVariation, animFrame, useModelCenter |  |
| `TurnOrActionToggle()` |  | restricted |

### Signatures

#### GetCameraFOVDefaults
```lua
GetCameraFOVDefaults() -> fieldOfViewDegreesDefault: number, fieldOfViewDegreesPlayerMin: number, fieldOfViewDegreesPlayerMax: number
```

#### GetUICameraInfo
```lua
GetUICameraInfo(uiCameraID: number) -> posX: number, posY: number, posZ: number, lookAtX: number, lookAtY: number, lookAtZ: number, animID: number, animVariation: number, animFrame: number, useModelCenter: bool
```
Flags: secret args only when untainted

#### TurnOrActionToggle
```lua
TurnOrActionToggle()
```
Flags: restricted

