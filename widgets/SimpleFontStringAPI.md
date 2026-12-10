# SimpleFontStringAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `CalculateScreenAreaFromCharacterSpan(leftIndex, rightIndex)` | areas | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Text |
| `CanNonSpaceWrap()` | wrap | ✅ | ✅ |  |
| `CanWordWrap()` | wrap | ✅ | ✅ |  |
| `ClearAlphaGradient()` |  | ✅ | ✅ |  |
| `ClearText()` |  | ✅ | ✅ |  |
| `FindCharacterIndexAtCoordinate(x, y)` | characterIndex, inside | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Text |
| `GetAlphaGradient()` | start, length | ✅ | ✅ |  |
| `GetFieldSize()` | fieldSize | ✅ | ✅ |  |
| `GetFont()` | fontFile, fontHeight, flags | ✅ | ✅ |  |
| `GetFontHeight(calculated)` | height | ✅ | ✅ |  |
| `GetFontObject()` | font | ✅ | ✅ |  |
| `GetIndentedWordWrap()` | wrap | ✅ | ✅ |  |
| `GetJustifyH()` | justifyH | ✅ | ✅ |  |
| `GetJustifyV()` | justifyV | ✅ | ✅ |  |
| `GetLineHeight()` | lineHeight | ✅ | ✅ |  |
| `GetMaxLines()` | maxLines | ✅ | ✅ |  |
| `GetNumLines()` | numLines | ✅ | ✅ |  |
| `GetRotation()` | radians | ✅ | ✅ |  |
| `GetScaleAnimationMode()` | scaleAnimationMode | ✅ | ✅ |  |
| `GetShadowColor()` | colorR, colorG, colorB, colorA | ✅ | ✅ |  |
| `GetShadowOffset()` | offsetX, offsetY | ✅ | ✅ |  |
| `GetSmoothScaling()` | smoothScaling | ✅ | ✅ |  |
| `GetSpacing()` | spacing | ✅ | ✅ |  |
| `GetStringHeight()` | height | ✅ | ✅ |  |
| `GetStringWidth()` | width | ✅ | ✅ |  |
| `GetText()` | text | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Text |
| `GetTextColor()` | colorR, colorG, colorB, colorA | ✅ | ✅ | secret for aspect: Enum.SecretAspect.VertexColor, Enum.SecretAspect.Alpha |
| `GetTextScale()` | textScale | ✅ | ✅ |  |
| `GetUnboundedStringWidth()` | width | ✅ | ✅ |  |
| `GetUnboundedStringWidthForText(text)` | width | ✅ | ✅ |  |
| `GetWrappedWidth()` | width | ✅ | ✅ |  |
| `IsTruncated()` | isTruncated | ✅ | ✅ |  |
| `OnColorsUpdated()` |  | ✅ | ✅ |  |
| `SetAlphaGradient(start, length)` | isWithinText | ✅ | ✅ |  |
| `SetDesaturateEmbeddedTextures(desaturate)` |  | ✅ | ✅ |  |
| `SetFixedColor(fixedColor)` |  | ✅ | ✅ |  |
| `SetFont(fontFile, fontHeight, [flags])` | success | ✅ | ✅ |  |
| `SetFontHeight(height)` |  | ✅ | ✅ |  |
| `SetFontObject(font)` |  | ✅ | ✅ |  |
| `SetFormattedText(text)` |  | ✅ | ✅ | secret args ok |
| `SetIndentedWordWrap(wrap)` |  | ✅ | ✅ |  |
| `SetJustifyH(justifyH)` |  | ✅ | ✅ |  |
| `SetJustifyV(justifyV)` |  | ✅ | ✅ |  |
| `SetMaxLines(maxLines)` |  | ✅ | ✅ |  |
| `SetNonSpaceWrap(wrap)` |  | ✅ | ✅ |  |
| `SetRotation(radians)` |  | ✅ | ✅ |  |
| `SetScaleAnimationMode(scaleAnimationMode)` |  | ✅ | ✅ | no secret args |
| `SetShadowColor(colorR, colorG, colorB, [a])` |  | ✅ | ✅ |  |
| `SetShadowOffset(offsetX, offsetY)` |  | ✅ | ✅ |  |
| `SetSmoothScaling(smoothScaling)` |  | ✅ | ✅ |  |
| `SetSpacing(spacing)` |  | ✅ | ✅ |  |
| `SetText(text)` |  | ✅ | ✅ | secret args ok |
| `SetTextColor(colorR, colorG, colorB, [a])` |  | ✅ | ✅ | secret args ok |
| `SetTextHeight(height)` |  | ✅ | ✅ |  |
| `SetTextScale(textScale)` |  | ✅ | ✅ |  |
| `SetTextToFit(text)` |  | ✅ | ✅ | secret args ok |
| `SetWordWrap(wrap)` |  | ✅ | ✅ |  |

### Signatures

#### CalculateScreenAreaFromCharacterSpan
```lua
CalculateScreenAreaFromCharacterSpan(leftIndex: luaIndex, rightIndex: luaIndex) -> areas: uiBoundsRect[]?
```
Flags: secret for aspect: Enum.SecretAspect.Text, secret args only when untainted

#### CanNonSpaceWrap
```lua
CanNonSpaceWrap() -> wrap: bool
```

#### CanWordWrap
```lua
CanWordWrap() -> wrap: bool
```

#### ClearAlphaGradient
```lua
ClearAlphaGradient()
```

#### ClearText
> Sets text to an empty string and removes the Text secret aspect.
```lua
ClearText()
```

#### FindCharacterIndexAtCoordinate
```lua
FindCharacterIndexAtCoordinate(x: uiUnit, y: uiUnit) -> characterIndex: luaIndex, inside: bool
```
Flags: secret for aspect: Enum.SecretAspect.Text, secret args only when untainted

#### GetAlphaGradient
```lua
GetAlphaGradient() -> start: number, length: number
```

#### GetFieldSize
```lua
GetFieldSize() -> fieldSize: number
```

#### GetFont
```lua
GetFont() -> fontFile: FontAsset?, fontHeight: uiUnit, flags: TBFFlags
```

#### GetFontHeight
```lua
GetFontHeight(calculated: bool) -> height: uiUnit
```
Flags: secret args only when untainted

#### GetFontObject
```lua
GetFontObject() -> font: SimpleFont
```

#### GetIndentedWordWrap
```lua
GetIndentedWordWrap() -> wrap: bool
```

#### GetJustifyH
```lua
GetJustifyH() -> justifyH: JustifyHorizontal
```

#### GetJustifyV
```lua
GetJustifyV() -> justifyV: JustifyVertical
```

#### GetLineHeight
```lua
GetLineHeight() -> lineHeight: uiUnit
```

#### GetMaxLines
```lua
GetMaxLines() -> maxLines: number
```

#### GetNumLines
```lua
GetNumLines() -> numLines: number
```

#### GetRotation
```lua
GetRotation() -> radians: number
```

#### GetScaleAnimationMode
```lua
GetScaleAnimationMode() -> scaleAnimationMode: FontStringScaleAnimationMode
```

#### GetShadowColor
```lua
GetShadowColor() -> colorR: number, colorG: number, colorB: number, colorA: number
```

#### GetShadowOffset
```lua
GetShadowOffset() -> offsetX: number, offsetY: number
```

#### GetSmoothScaling
```lua
GetSmoothScaling() -> smoothScaling: bool
```

#### GetSpacing
```lua
GetSpacing() -> spacing: uiUnit
```

#### GetStringHeight
```lua
GetStringHeight() -> height: uiUnit
```

#### GetStringWidth
```lua
GetStringWidth() -> width: uiUnit
```

#### GetText
```lua
GetText() -> text: cstring
```
Flags: secret for aspect: Enum.SecretAspect.Text

#### GetTextColor
```lua
GetTextColor() -> colorR: number, colorG: number, colorB: number, colorA: number
```
Flags: secret for aspect: Enum.SecretAspect.VertexColor, Enum.SecretAspect.Alpha

#### GetTextScale
```lua
GetTextScale() -> textScale: number
```

#### GetUnboundedStringWidth
```lua
GetUnboundedStringWidth() -> width: uiUnit
```

#### GetUnboundedStringWidthForText
```lua
GetUnboundedStringWidthForText(text: cstring) -> width: uiUnit
```
Flags: secret args only when untainted

#### GetWrappedWidth
```lua
GetWrappedWidth() -> width: uiUnit
```

#### IsTruncated
```lua
IsTruncated() -> isTruncated: bool
```

#### OnColorsUpdated
```lua
OnColorsUpdated()
```

#### SetAlphaGradient
```lua
SetAlphaGradient(start: number, length: number) -> isWithinText: bool
```
Flags: secret args only when untainted

#### SetDesaturateEmbeddedTextures
```lua
SetDesaturateEmbeddedTextures(desaturate: bool)
```
Flags: secret args only when untainted

#### SetFixedColor
```lua
SetFixedColor(fixedColor: bool)
```
Flags: secret args only when untainted

#### SetFont
```lua
SetFont(fontFile: FontAsset, fontHeight: uiFontHeight, flags: TBFFlags?) -> success: bool
```
Flags: secret args only when untainted

#### SetFontHeight
```lua
SetFontHeight(height: uiUnit)
```
Flags: secret args only when untainted

#### SetFontObject
```lua
SetFontObject(font: SimpleFont)
```
Flags: secret args only when untainted

#### SetFormattedText
```lua
SetFormattedText(text: cstring)
```
Flags: secret args ok

#### SetIndentedWordWrap
```lua
SetIndentedWordWrap(wrap: bool)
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

#### SetMaxLines
```lua
SetMaxLines(maxLines: number)
```
Flags: secret args only when untainted

#### SetNonSpaceWrap
```lua
SetNonSpaceWrap(wrap: bool)
```
Flags: secret args only when untainted

#### SetRotation
```lua
SetRotation(radians: number)
```
Flags: secret args only when untainted

#### SetScaleAnimationMode
```lua
SetScaleAnimationMode(scaleAnimationMode: FontStringScaleAnimationMode)
```
Flags: no secret args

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

#### SetSmoothScaling
```lua
SetSmoothScaling(smoothScaling: bool)
```
Flags: secret args only when untainted

#### SetSpacing
```lua
SetSpacing(spacing: uiUnit)
```
Flags: secret args only when untainted

#### SetText
```lua
SetText(text: cstring)
```
Flags: secret args ok

#### SetTextColor
```lua
SetTextColor(colorR: number, colorG: number, colorB: number, a: SingleColorValue?)
```
Flags: secret args ok

#### SetTextHeight
```lua
SetTextHeight(height: uiUnit)
```
Flags: secret args only when untainted

#### SetTextScale
```lua
SetTextScale(textScale: number)
```
Flags: secret args only when untainted

#### SetTextToFit
```lua
SetTextToFit(text: cstring)
```
Flags: secret args ok

#### SetWordWrap
```lua
SetWordWrap(wrap: bool)
```
Flags: secret args only when untainted

