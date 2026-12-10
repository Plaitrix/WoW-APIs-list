# ChromieTimeInfo (`C_ChromieTime`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ChromieTime.CloseUI()` |  | ✅ | ✅ |  |
| `C_ChromieTime.GetChromieTimeExpansionOption(expansionRecID)` | info | ✅ | ✅ |  |
| `C_ChromieTime.GetChromieTimeExpansionOptions()` | expansionOptions | ✅ | ✅ |  |
| `C_ChromieTime.SelectChromieTimeOption(chromieTimeExpansionInfoId)` |  | ✅ | ✅ |  |

### Signatures

#### C_ChromieTime.CloseUI
```lua
C_ChromieTime.CloseUI()
```

#### C_ChromieTime.GetChromieTimeExpansionOption
```lua
C_ChromieTime.GetChromieTimeExpansionOption(expansionRecID: number) -> info: ChromieTimeExpansionInfo?
```
Flags: secret args only when untainted

#### C_ChromieTime.GetChromieTimeExpansionOptions
```lua
C_ChromieTime.GetChromieTimeExpansionOptions() -> expansionOptions: ChromieTimeExpansionInfo[]
```

#### C_ChromieTime.SelectChromieTimeOption
```lua
C_ChromieTime.SelectChromieTimeOption(chromieTimeExpansionInfoId: number)
```
Flags: secret args only when untainted

## Tables (enums and structures)

### ChromieTimeExpansionInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | number |  |
| `name` | cstring |  |
| `description` | cstring |  |
| `mapAtlas` | textureAtlas |  |
| `previewAtlas` | textureAtlas |  |
| `completed` | bool |  |
| `alreadyOn` | bool |  |
| `recommended` | bool |  |
| `sortPriority` | number |  |

