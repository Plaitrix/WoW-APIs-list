# SimpleVectorGraphicsAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `ClearSVG()` |  | ✅ | ✅ |  |
| `GetSVGFileID()` | svgFile | ✅ | ✅ |  |
| `HasSVG()` | hasSVG | ✅ | ✅ |  |
| `SetSVG(svgAsset)` | success | ✅ | ✅ |  |

### Signatures

#### ClearSVG
```lua
ClearSVG()
```

#### GetSVGFileID
```lua
GetSVGFileID() -> svgFile: fileID
```

#### HasSVG
```lua
HasSVG() -> hasSVG: bool
```

#### SetSVG
```lua
SetSVG(svgAsset: FileAsset) -> success: bool
```
Flags: secret args only when untainted

