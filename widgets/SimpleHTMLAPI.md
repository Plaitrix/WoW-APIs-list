# SimpleHTMLAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetContentHeight()` | height | ✅ | ✅ |  |
| `GetFont(textType)` | fontFile, height, flags | ✅ | ✅ |  |
| `GetFontObject(textType)` | font | ✅ | ✅ |  |
| `GetHyperlinkFormat()` | format | ✅ | ✅ |  |
| `GetIndentedWordWrap(textType)` | wordWrap | ✅ | ✅ |  |
| `GetJustifyH(textType)` | justifyH | ✅ | ✅ |  |
| `GetJustifyV(textType)` | justifyV | ✅ | ✅ |  |
| `GetShadowColor(textType)` | colorR, colorG, colorB, colorA | ✅ | ✅ |  |
| `GetShadowOffset(textType)` | offsetX, offsetY | ✅ | ✅ |  |
| `GetSpacing(textType)` | spacing | ✅ | ✅ |  |
| `GetTextColor(textType)` | colorR, colorG, colorB, colorA | ✅ | ✅ |  |
| `GetTextData()` | content | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Text |
| `SetFont(textType, fontFile, height, flags)` |  | ✅ | ✅ |  |
| `SetFontObject(textType, font)` |  | ✅ | ✅ |  |
| `SetHyperlinkFormat(format)` |  | ✅ | ✅ |  |
| `SetIndentedWordWrap(textType, wordWrap)` |  | ✅ | ✅ |  |
| `SetJustifyH(textType, justifyH)` |  | ✅ | ✅ |  |
| `SetJustifyV(textType, justifyV)` |  | ✅ | ✅ |  |
| `SetShadowColor(textType, colorR, colorG, colorB, [a])` |  | ✅ | ✅ |  |
| `SetShadowOffset(textType, offsetX, offsetY)` |  | ✅ | ✅ |  |
| `SetSpacing(textType, spacing)` |  | ✅ | ✅ |  |
| `SetText(text, ignoreMarkup)` |  | ✅ | ✅ |  |
| `SetTextColor(textType, colorR, colorG, colorB, [a])` |  | ✅ | ✅ |  |

### Signatures

#### GetContentHeight
```lua
GetContentHeight() -> height: uiUnit
```

#### GetFont
```lua
GetFont(textType: HTMLTextType) -> fontFile: cstring, height: uiFontHeight, flags: TBFFlags
```
Flags: secret args only when untainted

#### GetFontObject
```lua
GetFontObject(textType: HTMLTextType) -> font: SimpleFont
```
Flags: secret args only when untainted

#### GetHyperlinkFormat
```lua
GetHyperlinkFormat() -> format: cstring
```

#### GetIndentedWordWrap
```lua
GetIndentedWordWrap(textType: HTMLTextType) -> wordWrap: bool
```
Flags: secret args only when untainted

#### GetJustifyH
```lua
GetJustifyH(textType: HTMLTextType) -> justifyH: JustifyHorizontal
```
Flags: secret args only when untainted

#### GetJustifyV
```lua
GetJustifyV(textType: HTMLTextType) -> justifyV: JustifyVertical
```
Flags: secret args only when untainted

#### GetShadowColor
```lua
GetShadowColor(textType: HTMLTextType) -> colorR: number, colorG: number, colorB: number, colorA: number
```
Flags: secret args only when untainted

#### GetShadowOffset
```lua
GetShadowOffset(textType: HTMLTextType) -> offsetX: number, offsetY: number
```
Flags: secret args only when untainted

#### GetSpacing
```lua
GetSpacing(textType: HTMLTextType) -> spacing: uiUnit
```
Flags: secret args only when untainted

#### GetTextColor
```lua
GetTextColor(textType: HTMLTextType) -> colorR: number, colorG: number, colorB: number, colorA: number
```
Flags: secret args only when untainted

#### GetTextData
```lua
GetTextData() -> content: HTMLContentNode[]
```
Flags: secret for aspect: Enum.SecretAspect.Text

#### SetFont
```lua
SetFont(textType: HTMLTextType, fontFile: cstring, height: uiFontHeight, flags: TBFFlags)
```
Flags: secret args only when untainted

#### SetFontObject
```lua
SetFontObject(textType: HTMLTextType, font: SimpleFont)
```
Flags: secret args only when untainted

#### SetHyperlinkFormat
```lua
SetHyperlinkFormat(format: cstring)
```
Flags: secret args only when untainted

#### SetIndentedWordWrap
```lua
SetIndentedWordWrap(textType: HTMLTextType, wordWrap: bool)
```
Flags: secret args only when untainted

#### SetJustifyH
```lua
SetJustifyH(textType: HTMLTextType, justifyH: JustifyHorizontal)
```
Flags: secret args only when untainted

#### SetJustifyV
```lua
SetJustifyV(textType: HTMLTextType, justifyV: JustifyVertical)
```
Flags: secret args only when untainted

#### SetShadowColor
```lua
SetShadowColor(textType: HTMLTextType, colorR: number, colorG: number, colorB: number, a: SingleColorValue?)
```
Flags: secret args only when untainted

#### SetShadowOffset
```lua
SetShadowOffset(textType: HTMLTextType, offsetX: number, offsetY: number)
```
Flags: secret args only when untainted

#### SetSpacing
```lua
SetSpacing(textType: HTMLTextType, spacing: uiUnit)
```
Flags: secret args only when untainted

#### SetText
```lua
SetText(text: cstring, ignoreMarkup: bool)
```
Flags: secret args only when untainted

#### SetTextColor
```lua
SetTextColor(textType: HTMLTextType, colorR: number, colorG: number, colorB: number, a: SingleColorValue?)
```
Flags: secret args only when untainted

