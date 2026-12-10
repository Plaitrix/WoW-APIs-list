# XMLUtil (`C_XMLUtil`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_XMLUtil.GetTemplateInfo(name)` | info |  |
| `C_XMLUtil.GetTemplates()` | templates |  |

### Signatures

#### C_XMLUtil.GetTemplateInfo
```lua
C_XMLUtil.GetTemplateInfo(name: cstring) -> info: XMLTemplateInfo
```
Flags: secret args only when untainted

#### C_XMLUtil.GetTemplates
```lua
C_XMLUtil.GetTemplates() -> templates: XMLTemplateListInfo[]
```

## Tables (enums and structures)

### XMLTemplateInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `type` | cstring |  |
| `width` | number |  |
| `height` | number |  |
| `keyValues` | XMLTemplateKeyValue[] |  |
| `inherits` | cstring? |  |
| `sourceLocation` | string |  |

### XMLTemplateKeyValue (Structure)
| Field | Type | Notes |
|---|---|---|
| `key` | cstring |  |
| `keyType` | cstring |  |
| `type` | cstring |  |
| `value` | cstring |  |

### XMLTemplateListInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `type` | cstring |  |

