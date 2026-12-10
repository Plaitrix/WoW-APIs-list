# CovenantPreview (`C_CovenantPreview`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_CovenantPreview.CloseFromUI()` |  | ✅ | ✅ |  |
| `C_CovenantPreview.GetCovenantInfoForPlayerChoiceResponseID(playerChoiceResponseID)` | previewInfo | ✅ | ✅ |  |

### Signatures

#### C_CovenantPreview.CloseFromUI
```lua
C_CovenantPreview.CloseFromUI()
```

#### C_CovenantPreview.GetCovenantInfoForPlayerChoiceResponseID
```lua
C_CovenantPreview.GetCovenantInfoForPlayerChoiceResponseID(playerChoiceResponseID: number) -> previewInfo: CovenantPreviewInfo
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `COVENANT_PREVIEW_CLOSE` |  | ✅ | ✅ |  |
| `COVENANT_PREVIEW_OPEN` | previewInfo | ✅ | ✅ |  |

## Tables (enums and structures)

### CovenantAbilityInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `spellID` | number |  |
| `type` | CovenantAbilityType |  |

### CovenantFeatureInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `description` | cstring |  |
| `texture` | number |  |

### CovenantPreviewInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `textureKit` | textureKit |  |
| `transmogSetID` | number |  |
| `mountID` | number |  |
| `covenantName` | string |  |
| `covenantZone` | string |  |
| `description` | string |  |
| `covenantCrest` | textureAtlas |  |
| `covenantAbilities` | CovenantAbilityInfo[] |  |
| `fromPlayerChoice` | bool |  |
| `covenantSoulbinds` | CovenantSoulbindInfo[] |  |
| `featureInfo` | CovenantFeatureInfo |  |

### CovenantSoulbindInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `spellID` | number |  |
| `uiTextureKit` | textureKit |  |
| `name` | cstring |  |
| `description` | cstring |  |
| `sortOrder` | number |  |

