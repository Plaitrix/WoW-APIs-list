# FogOfWar (`C_FogOfWar`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_FogOfWar.GetFogOfWarForMap(uiMapID)` | fogOfWarID | ✅ | ✅ |  |
| `C_FogOfWar.GetFogOfWarInfo(fogOfWarID)` | fogOfWarInfo | ✅ | ✅ |  |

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

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `FOG_OF_WAR_UPDATED` |  | ✅ | ✅ | unique |

## Tables (enums and structures)

### FogOfWarInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `fogOfWarID` | number |  |
| `backgroundAtlas` | textureAtlas |  |
| `maskAtlas` | textureAtlas |  |
| `maskScalar` | number |  |

