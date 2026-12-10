# FrameAPIUnitPositionFrame (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `AddUnit(unitTokenString, asset, [width], [height], [r], [g], [b], [a], [sublayer], [showFacing])` |  |  |
| `ClearUnits()` |  |  |
| `FinalizeUnits()` |  |  |
| `GetMouseOverUnits()` | units |  |
| `GetPlayerPingScale()` | scale |  |
| `GetUiMapID()` | mapID |  |
| `SetPlayerPingScale(scale)` |  |  |
| `SetPlayerPingTexture(textureType, asset, width, height)` |  |  |
| `SetUiMapID(mapID)` |  |  |
| `SetUnitColor(unit, colorR, colorG, colorB, colorA)` |  |  |
| `StartPlayerPing(duration, fadeDuration)` |  |  |
| `StopPlayerPing()` |  |  |

### Signatures

#### AddUnit
```lua
AddUnit(unitTokenString: cstring, asset: TextureAssetDisk, width: uiUnit?, height: uiUnit?, r: number?, g: number?, b: number?, a: number?, sublayer: number?, showFacing: bool?)
```
Flags: secret args only when untainted

#### ClearUnits
```lua
ClearUnits()
```

#### FinalizeUnits
```lua
FinalizeUnits()
```

#### GetMouseOverUnits
```lua
GetMouseOverUnits() -> units: UnitTokenType
```

#### GetPlayerPingScale
```lua
GetPlayerPingScale() -> scale: number
```

#### GetUiMapID
```lua
GetUiMapID() -> mapID: number
```

#### SetPlayerPingScale
```lua
SetPlayerPingScale(scale: number)
```
Flags: secret args only when untainted

#### SetPlayerPingTexture
```lua
SetPlayerPingTexture(textureType: PingTextureType, asset: FileAsset, width: uiUnit, height: uiUnit)
```
Flags: secret args only when untainted

#### SetUiMapID
```lua
SetUiMapID(mapID: number)
```
Flags: secret args only when untainted

#### SetUnitColor
```lua
SetUnitColor(unit: UnitTokenType, colorR: number, colorG: number, colorB: number, colorA: number)
```
Flags: secret args only when untainted

#### StartPlayerPing
```lua
StartPlayerPing(duration: number, fadeDuration: number)
```
Flags: secret args only when untainted

#### StopPlayerPing
```lua
StopPlayerPing()
```

