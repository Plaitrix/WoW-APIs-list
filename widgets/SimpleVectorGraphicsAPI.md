# SimpleVectorGraphicsAPI (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `ClearSVG()` |  |  |
| `GetSVGFileID()` | svgFile |  |
| `HasSVG()` | hasSVG |  |
| `SetSVG(svgAsset)` | success |  |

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

