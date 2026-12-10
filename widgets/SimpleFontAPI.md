# SimpleFontAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `CopyFontObject(sourceFont)` |  | ✅ | ✅ |  |
| `GetAlpha()` | alpha | ✅ | ✅ |  |
| `GetFont()` | fontFile, height, flags | ✅ | ✅ |  |
| `GetFontHeight()` | height | ✅ | ✅ |  |
| `GetFontObject()` | font | ✅ | ✅ |  |
| `GetFontObjectForAlphabet(alphabet)` | font | ✅ | ✅ |  |
| `GetIndentedWordWrap()` | wordWrap | ✅ | ✅ |  |
| `GetJustifyH()` | justifyH | ✅ | ✅ |  |
| `GetJustifyV()` | justifyV | ✅ | ✅ |  |
| `GetShadowColor()` | colorR, colorG, colorB, colorA | ✅ | ✅ |  |
| `GetShadowOffset()` | offsetX, offsetY | ✅ | ✅ |  |
| `GetSpacing()` | spacing | ✅ | ✅ |  |
| `GetTextColor()` | colorR, colorG, colorB, colorA | ✅ | ✅ |  |
| `SetAlpha(alpha)` |  | ✅ | ✅ |  |
| `SetFont(fontFile, height, flags)` |  | ✅ | ✅ |  |
| `SetFontHeight(height)` |  | ✅ | ✅ |  |
| `SetFontObject(font)` |  | ✅ | ✅ |  |
| `SetIndentedWordWrap(wordWrap)` |  | ✅ | ✅ |  |
| `SetJustifyH(justifyH)` |  | ✅ | ✅ |  |
| `SetJustifyV(justifyV)` |  | ✅ | ✅ |  |
| `SetShadowColor(colorR, colorG, colorB, [a])` |  | ✅ | ✅ |  |
| `SetShadowOffset(offsetX, offsetY)` |  | ✅ | ✅ |  |
| `SetSpacing(spacing)` |  | ✅ | ✅ |  |
| `SetTextColor(colorR, colorG, colorB, [a])` |  | ✅ | ✅ |  |

### Signatures

#### CopyFontObject
```lua
CopyFontObject(sourceFont: SimpleFont)
```
Flags: secret args only when untainted

#### GetAlpha
```lua
GetAlpha() -> alpha: SingleColorValue
```

#### GetFont
```lua
GetFont() -> fontFile: cstring, height: uiFontHeight, flags: TBFFlags
```

#### GetFontHeight
> Return is either in uiUnits or internal height due to fixedHeight.
```lua
GetFontHeight() -> height: number
```

#### GetFontObject
```lua
GetFontObject() -> font: SimpleFont
```

#### GetFontObjectForAlphabet
```lua
GetFontObjectForAlphabet(alphabet: FontAlphabet) -> font: SimpleFont
```
Flags: secret args only when untainted

#### GetIndentedWordWrap
```lua
GetIndentedWordWrap() -> wordWrap: bool
```

#### GetJustifyH
```lua
GetJustifyH() -> justifyH: JustifyHorizontal
```

#### GetJustifyV
```lua
GetJustifyV() -> justifyV: JustifyVertical
```

#### GetShadowColor
```lua
GetShadowColor() -> colorR: number, colorG: number, colorB: number, colorA: number
```

#### GetShadowOffset
```lua
GetShadowOffset() -> offsetX: number, offsetY: number
```

#### GetSpacing
```lua
GetSpacing() -> spacing: uiUnit
```

#### GetTextColor
```lua
GetTextColor() -> colorR: number, colorG: number, colorB: number, colorA: number
```

#### SetAlpha
```lua
SetAlpha(alpha: SingleColorValue)
```
Flags: secret args only when untainted

#### SetFont
```lua
SetFont(fontFile: cstring, height: uiFontHeight, flags: TBFFlags)
```
Flags: secret args only when untainted

#### SetFontHeight
> Preserves all flags, does correct height conversion due to fixedHeight.
```lua
SetFontHeight(height: number)
```
Flags: secret args only when untainted

#### SetFontObject
```lua
SetFontObject(font: SimpleFont)
```
Flags: secret args only when untainted

#### SetIndentedWordWrap
```lua
SetIndentedWordWrap(wordWrap: bool)
```
Flags: secret args only when untainted

#### SetJustifyH
```lua
SetJustifyH(justifyH: JustifyHorizontal)
```
Flags: secret args only when untainted

#### SetJustifyV
```lua
SetJustifyV(justifyV: JustifyVertical)
```
Flags: secret args only when untainted

#### SetShadowColor
```lua
SetShadowColor(colorR: number, colorG: number, colorB: number, a: SingleColorValue?)
```
Flags: secret args only when untainted

#### SetShadowOffset
```lua
SetShadowOffset(offsetX: number, offsetY: number)
```
Flags: secret args only when untainted

#### SetSpacing
```lua
SetSpacing(spacing: uiUnit)
```
Flags: secret args only when untainted

#### SetTextColor
```lua
SetTextColor(colorR: number, colorG: number, colorB: number, a: SingleColorValue?)
```
Flags: secret args only when untainted

