# Camera (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetCameraFOVDefaults()` | fieldOfViewDegreesDefault, fieldOfViewDegreesPlayerMin, fieldOfViewDegreesPlayerMax | ✅ | ✅ |  |
| `GetUICameraInfo(uiCameraID)` | posX, posY, posZ, lookAtX, lookAtY, lookAtZ, animID, animVariation, animFrame, useModelCenter | ✅ | ✅ |  |
| `TurnOrActionToggle()` |  | ✅ | ❌ | restricted |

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
Not in Forever.
Flags: restricted

