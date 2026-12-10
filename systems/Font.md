# Font (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `CreateFontFamily(name, members)` | fontFamily |  |
| `GetFontInfo(fontObject)` | info |  |
| `GetFonts()` | fontNames |  |

### Signatures

#### CreateFontFamily
```lua
CreateFontFamily(name: cstring, members: CreateFontFamilyMemberInfo[]) -> fontFamily: SimpleFont
```
Flags: secret args only when untainted

#### GetFontInfo
```lua
GetFontInfo(fontObject: SimpleFont) -> info: FontScriptInfo?
```
Flags: secret args only when untainted

#### GetFonts
```lua
GetFonts() -> fontNames: cstring[]
```

## Tables (enums and structures)

### CreateFontFamilyMemberInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `alphabet` | FontAlphabet |  |
| `file` | cstring |  |
| `height` | uiFontHeight |  |
| `flags` | TBFFlags |  |

### FontScriptInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `color` | ColorMixin |  |
| `height` | number |  |
| `outline` | string |  |
| `shadow` | FontScriptShadowInfo? |  |
| `fontObject` | SimpleFont |  |
| `canBeUserScaled` | bool |  |

### FontScriptShadowInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `color` | ColorMixin |  |
| `x` | number |  |
| `y` | number |  |

