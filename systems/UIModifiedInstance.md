# UIModifiedInstance (`C_ModifiedInstance`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ModifiedInstance.GetModifiedInstanceInfoFromMapID(mapID)` | info | ✅ | ✅ |  |

### Signatures

#### C_ModifiedInstance.GetModifiedInstanceInfoFromMapID
```lua
C_ModifiedInstance.GetModifiedInstanceInfoFromMapID(mapID: number) -> info: ModifiedInstanceInfo
```
Flags: secret args only when untainted

## Tables (enums and structures)

### ModifiedInstanceInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `lfrItemLevel` | number? |  |
| `normalItemLevel` | number? |  |
| `heroicItemLevel` | number? |  |
| `mythicItemLevel` | number? |  |
| `uiTextureKit` | textureKit |  |
| `description` | string |  |

