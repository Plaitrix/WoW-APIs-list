# FogOfWar (`C_FogOfWar`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_FogOfWar.GetFogOfWarForMap(uiMapID)` | fogOfWarID |  |
| `C_FogOfWar.GetFogOfWarInfo(fogOfWarID)` | fogOfWarInfo |  |

### Signatures

#### C_FogOfWar.GetFogOfWarForMap
```lua
C_FogOfWar.GetFogOfWarForMap(uiMapID: number) -> fogOfWarID: number?
```
Flags: secret args only when untainted

#### C_FogOfWar.GetFogOfWarInfo
```lua
C_FogOfWar.GetFogOfWarInfo(fogOfWarID: number) -> fogOfWarInfo: FogOfWarInfo?
```
Flags: secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `FOG_OF_WAR_UPDATED` |  | unique |

## Tables (enums and structures)

### FogOfWarInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `fogOfWarID` | number |  |
| `backgroundAtlas` | textureAtlas |  |
| `maskAtlas` | textureAtlas |  |
| `maskScalar` | number |  |

