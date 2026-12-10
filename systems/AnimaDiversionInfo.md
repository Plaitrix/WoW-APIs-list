# AnimaDiversionInfo (`C_AnimaDiversion`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_AnimaDiversion.CloseUI()` |  | ✅ | ✅ |  |
| `C_AnimaDiversion.GetAnimaDiversionNodes()` | animaNodes | ✅ | ✅ |  |
| `C_AnimaDiversion.GetOriginPosition()` | normalizedPosition | ✅ | ✅ |  |
| `C_AnimaDiversion.GetReinforceProgress()` | progress | ✅ | ✅ |  |
| `C_AnimaDiversion.GetTextureKit()` | textureKit | ✅ | ✅ |  |
| `C_AnimaDiversion.OpenAnimaDiversionUI()` |  | ✅ | ✅ |  |
| `C_AnimaDiversion.SelectAnimaNode(talentID, temporary)` |  | ✅ | ✅ | restricted |

### Signatures

#### C_AnimaDiversion.CloseUI
```lua
C_AnimaDiversion.CloseUI()
```

#### C_AnimaDiversion.GetAnimaDiversionNodes
```lua
C_AnimaDiversion.GetAnimaDiversionNodes() -> animaNodes: AnimaDiversionNodeInfo[]
```

#### C_AnimaDiversion.GetOriginPosition
```lua
C_AnimaDiversion.GetOriginPosition() -> normalizedPosition: Vector2DMixin?
```

#### C_AnimaDiversion.GetReinforceProgress
```lua
C_AnimaDiversion.GetReinforceProgress() -> progress: number
```

#### C_AnimaDiversion.GetTextureKit
```lua
C_AnimaDiversion.GetTextureKit() -> textureKit: textureKit
```

#### C_AnimaDiversion.OpenAnimaDiversionUI
```lua
C_AnimaDiversion.OpenAnimaDiversionUI()
```

#### C_AnimaDiversion.SelectAnimaNode
```lua
C_AnimaDiversion.SelectAnimaNode(talentID: number, temporary: bool)
```
Flags: restricted, secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ANIMA_DIVERSION_CLOSE` |  | ✅ | ✅ |  |
| `ANIMA_DIVERSION_OPEN` | info | ✅ | ✅ |  |
| `ANIMA_DIVERSION_TALENT_UPDATED` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### AnimaDiversionCostInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `currencyID` | number |  |
| `quantity` | number |  |

### AnimaDiversionFrameInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `textureKit` | textureKit |  |
| `title` | string |  |
| `mapID` | number |  |

### AnimaDiversionNodeInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `talentID` | number |  |
| `name` | string |  |
| `description` | string |  |
| `costs` | AnimaDiversionCostInfo[] |  |
| `currencyID` | number |  |
| `icon` | number |  |
| `normalizedPosition` | Vector2DMixin |  |
| `state` | AnimaDiversionNodeState |  |

### AnimaDiversionNodeState (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Unavailable` | AnimaDiversionNodeState | = 0 |
| `Available` | AnimaDiversionNodeState | = 1 |
| `SelectedTemporary` | AnimaDiversionNodeState | = 2 |
| `SelectedPermanent` | AnimaDiversionNodeState | = 3 |
| `Cooldown` | AnimaDiversionNodeState | = 4 |

