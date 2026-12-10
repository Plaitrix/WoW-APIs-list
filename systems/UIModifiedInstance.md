# UIModifiedInstance (`C_ModifiedInstance`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_ModifiedInstance.GetModifiedInstanceInfoFromMapID(mapID)` | info |  |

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

