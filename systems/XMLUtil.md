# XMLUtil (`C_XMLUtil`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_XMLUtil.GetTemplateInfo(name)` | info | ✅ | ✅ |  |
| `C_XMLUtil.GetTemplates()` | templates | ✅ | ✅ |  |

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

