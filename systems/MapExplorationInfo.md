# MapExplorationInfo (`C_MapExplorationInfo`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes
- **Forever full check (2026-12-10):** 2 functions, 1 events, 2 tables. Identical to Retail.

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_MapExplorationInfo.GetExploredAreaIDsAtPosition(uiMapID, normalizedPosition)` | areaID |  |
| `C_MapExplorationInfo.GetExploredMapTextures(uiMapID)` | overlayInfo |  |

### Signatures

#### C_MapExplorationInfo.GetExploredAreaIDsAtPosition
```lua
C_MapExplorationInfo.GetExploredAreaIDsAtPosition(uiMapID: number, normalizedPosition: Vector2DMixin) -> areaID: number[]?
```
Flags: secret args only when untainted

#### C_MapExplorationInfo.GetExploredMapTextures
```lua
C_MapExplorationInfo.GetExploredMapTextures(uiMapID: number) -> overlayInfo: UiMapExplorationInfo[]
```
Flags: secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `MAP_EXPLORATION_UPDATED` |  |  |

## Tables (enums and structures)

### UiMapExplorationHitRect (Structure)
| Field | Type | Notes |
|---|---|---|
| `top` | number |  |
| `bottom` | number |  |
| `left` | number |  |
| `right` | number |  |

### UiMapExplorationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `textureWidth` | number |  |
| `textureHeight` | number |  |
| `offsetX` | number |  |
| `offsetY` | number |  |
| `isShownByMouseOver` | bool |  |
| `isDrawOnTopLayer` | bool |  |
| `fileDataIDs` | number[] |  |
| `hitRect` | UiMapExplorationHitRect |  |

