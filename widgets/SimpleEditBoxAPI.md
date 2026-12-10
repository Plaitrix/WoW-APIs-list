# SimpleEditBoxAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `AddHistoryLine(text)` |  | ✅ | ✅ |  |
| `ClearFocus()` |  | ✅ | ✅ |  |
| `ClearHighlightText()` |  | ✅ | ✅ |  |
| `ClearHistory()` |  | ✅ | ✅ |  |
| `Disable()` |  | ✅ | ✅ |  |
| `Enable()` |  | ✅ | ✅ |  |
| `GetAltArrowKeyMode()` | altMode | ✅ | ✅ |  |
| `GetBlinkSpeed()` | cursorBlinkSpeedSec | ✅ | ✅ |  |
| `GetCursorPosition()` | cursorPosition | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Cursor, Enum.SecretAspect.Text |
| `GetDisplayText()` | displayText | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Text |
| `GetFont()` | name, fontHeight, flags | ✅ | ✅ |  |
| `GetFontObject()` | font | ✅ | ✅ |  |
| `GetHighlightColor()` | colorR, colorG, colorB, colorA | ✅ | ✅ |  |
| `GetHistoryLines()` | numHistoryLines | ✅ | ✅ |  |
| `GetIndentedWordWrap()` | isIndented | ✅ | ✅ |  |
| `GetInputLanguage()` | language | ✅ | ✅ |  |
| `GetJustifyH()` | justifyH | ✅ | ✅ |  |
| `GetJustifyV()` | justifyV | ✅ | ✅ |  |
| `GetMaxBytes()` | maxBytes | ✅ | ✅ |  |
| `GetMaxLetters()` | maxLetters | ✅ | ✅ |  |
| `GetNumLetters()` | numLetters | ✅ | ✅ |  |
| `GetNumLines()` | lines | ✅ | ✅ |  |
| `GetNumber()` | number | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Text |
| `GetShadowColor()` | colorR, colorG, colorB, colorA | ✅ | ✅ |  |
| `GetShadowOffset()` | offsetX, offsetY | ✅ | ✅ |  |
| `GetSpacing()` | fontHeight | ✅ | ✅ |  |
| `GetText()` | text | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Text |
| `GetTextColor()` | colorR, colorG, colorB, colorA | ✅ | ✅ |  |
| `GetTextInsets()` | left, right, top, bottom | ✅ | ✅ |  |
| `GetUTF8CursorPosition()` | cursorPosition | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Cursor, Enum.SecretAspect.Text |
| `GetVisibleTextByteLimit()` | maxVisibleBytes | ✅ | ✅ |  |
| `HasFocus()` | hasFocus | ✅ | ✅ |  |
| `HasText()` | hasText | ✅ | ✅ |  |
| `HighlightText(start, stop)` |  | ✅ | ✅ |  |
| `Insert(text)` |  | ✅ | ✅ |  |
| `IsAlphabeticOnly()` | enabled | ✅ | ✅ |  |
| `IsAutoFocus()` | autoFocus | ✅ | ✅ |  |
| `IsCountInvisibleLetters()` | countInvisibleLetters | ✅ | ✅ |  |
| `IsEnabled()` | isEnabled | ✅ | ✅ |  |
| `IsInIMECompositionMode()` | isInIMECompositionMode | ✅ | ✅ |  |
| `IsMultiLine()` | multiline | ✅ | ✅ |  |
| `IsNumeric()` | isNumeric | ✅ | ✅ |  |
| `IsNumericFullRange()` | isNumeric | ✅ | ✅ |  |
| `IsPassword()` | isPassword | ✅ | ✅ |  |
| `IsSecureText()` | isSecure | ✅ | ✅ | secret for aspect: Enum.SecretAspect.SecureText |
| `ResetInputMode()` |  | ✅ | ✅ |  |
| `SetAlphabeticOnly(enabled)` |  | ✅ | ✅ |  |
| `SetAltArrowKeyMode(altMode)` |  | ✅ | ✅ |  |
| `SetAutoFocus(autoFocus)` |  | ✅ | ✅ |  |
| `SetBlinkSpeed(cursorBlinkSpeedSec)` |  | ✅ | ✅ |  |
| `SetCountInvisibleLetters(countInvisibleLetters)` |  | ✅ | ✅ |  |
| `SetCursorPosition(cursorPosition)` |  | ✅ | ✅ |  |
| `SetEnabled(enabled)` |  | ✅ | ✅ |  |
| `SetFocus()` |  | ✅ | ✅ |  |
| `SetFont(fontFile, height, flags)` | success | ✅ | ✅ |  |
| `SetFontObject(font)` |  | ✅ | ✅ |  |
| `SetHighlightColor(colorR, colorG, colorB, [a])` |  | ✅ | ✅ |  |
| `SetHistoryLines(numHistoryLines)` |  | ✅ | ✅ |  |
| `SetIndentedWordWrap(isIndented)` |  | ✅ | ✅ |  |
| `SetJustifyH(justifyH)` |  | ✅ | ✅ |  |
| `SetJustifyV(justifyV)` |  | ✅ | ✅ |  |
| `SetMaxBytes(maxBytes)` |  | ✅ | ✅ |  |
| `SetMaxLetters(maxLetters)` |  | ✅ | ✅ |  |
| `SetMultiLine(multiline)` |  | ✅ | ✅ |  |
| `SetNumber(number)` |  | ✅ | ✅ |  |
| `SetNumeric(isNumeric)` |  | ✅ | ✅ |  |
| `SetNumericFullRange(isNumeric)` |  | ✅ | ✅ |  |
| `SetPassword(isPassword)` |  | ✅ | ✅ |  |
| `SetSecureText(isSecure)` |  | ✅ | ✅ |  |
| `SetSecurityDisablePaste()` |  | ✅ | ✅ |  |
| `SetSecurityDisableSetText()` |  | ✅ | ✅ |  |
| `SetShadowColor(colorR, colorG, colorB, [a])` |  | ✅ | ✅ |  |
| `SetShadowOffset(offsetX, offsetY)` |  | ✅ | ✅ |  |
| `SetSpacing(fontHeight)` |  | ✅ | ✅ |  |
| `SetText(text)` |  | ✅ | ✅ |  |
| `SetTextColor(colorR, colorG, colorB, [a])` |  | ✅ | ✅ |  |
| `SetTextInsets(left, right, top, bottom)` |  | ✅ | ✅ |  |
| `SetVisibleTextByteLimit(maxVisibleBytes)` |  | ✅ | ✅ |  |
| `ToggleInputLanguage()` |  | ✅ | ✅ |  |

### Signatures

#### AddHistoryLine
```lua
AddHistoryLine(text: cstring)
```
Flags: secret args only when untainted

#### ClearFocus
```lua
ClearFocus()
```

#### ClearHighlightText
```lua
ClearHighlightText()
```

#### ClearHistory
```lua
ClearHistory()
```

#### Disable
```lua
Disable()
```

#### Enable
```lua
Enable()
```

#### GetAltArrowKeyMode
```lua
GetAltArrowKeyMode() -> altMode: bool
```

#### GetBlinkSpeed
```lua
GetBlinkSpeed() -> cursorBlinkSpeedSec: number
```

#### GetCursorPosition
```lua
GetCursorPosition() -> cursorPosition: number
```
Flags: secret for aspect: Enum.SecretAspect.Cursor, Enum.SecretAspect.Text

#### GetDisplayText
```lua
GetDisplayText() -> displayText: string
```
Flags: secret for aspect: Enum.SecretAspect.Text

#### GetFont
```lua
GetFont() -> name: cstring, fontHeight: uiUnit, flags: TBFFlags
```

#### GetFontObject
```lua
GetFontObject() -> font: SimpleFont
```

#### GetHighlightColor
```lua
GetHighlightColor() -> colorR: number, colorG: number, colorB: number, colorA: number
```

#### GetHistoryLines
```lua
GetHistoryLines() -> numHistoryLines: number
```

#### GetIndentedWordWrap
```lua
GetIndentedWordWrap() -> isIndented: bool
```

#### GetInputLanguage
```lua
GetInputLanguage() -> language: cstring
```

#### GetJustifyH
```lua
GetJustifyH() -> justifyH: JustifyHorizontal
```

#### GetJustifyV
```lua
GetJustifyV() -> justifyV: JustifyVertical
```

#### GetMaxBytes
```lua
GetMaxBytes() -> maxBytes: number
```

#### GetMaxLetters
```lua
GetMaxLetters() -> maxLetters: number
```

#### GetNumLetters
```lua
GetNumLetters() -> numLetters: number
```

#### GetNumLines
```lua
GetNumLines() -> lines: number
```

#### GetNumber
```lua
GetNumber() -> number: number?
```
Flags: secret for aspect: Enum.SecretAspect.Text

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
GetSpacing() -> fontHeight: uiUnit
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

#### GetTextInsets
```lua
GetTextInsets() -> left: uiUnit, right: uiUnit, top: uiUnit, bottom: uiUnit
```

#### GetUTF8CursorPosition
```lua
GetUTF8CursorPosition() -> cursorPosition: number
```
Flags: secret for aspect: Enum.SecretAspect.Cursor, Enum.SecretAspect.Text

#### GetVisibleTextByteLimit
```lua
GetVisibleTextByteLimit() -> maxVisibleBytes: number
```

#### HasFocus
```lua
HasFocus() -> hasFocus: bool
```

#### HasText
```lua
HasText() -> hasText: bool
```

#### HighlightText
```lua
HighlightText(start: number, stop: number)
```
Flags: secret args only when untainted

#### Insert
```lua
Insert(text: cstring)
```
Flags: secret args only when untainted

#### IsAlphabeticOnly
```lua
IsAlphabeticOnly() -> enabled: bool
```

#### IsAutoFocus
```lua
IsAutoFocus() -> autoFocus: bool
```

#### IsCountInvisibleLetters
```lua
IsCountInvisibleLetters() -> countInvisibleLetters: bool
```

#### IsEnabled
```lua
IsEnabled() -> isEnabled: bool
```

#### IsInIMECompositionMode
```lua
IsInIMECompositionMode() -> isInIMECompositionMode: bool
```

#### IsMultiLine
```lua
IsMultiLine() -> multiline: bool
```

#### IsNumeric
```lua
IsNumeric() -> isNumeric: bool
```

#### IsNumericFullRange
```lua
IsNumericFullRange() -> isNumeric: bool
```

#### IsPassword
```lua
IsPassword() -> isPassword: bool
```

#### IsSecureText
```lua
IsSecureText() -> isSecure: bool
```
Flags: secret for aspect: Enum.SecretAspect.SecureText

#### ResetInputMode
```lua
ResetInputMode()
```

#### SetAlphabeticOnly
```lua
SetAlphabeticOnly(enabled: bool)
```
Flags: secret args only when untainted

#### SetAltArrowKeyMode
```lua
SetAltArrowKeyMode(altMode: bool)
```
Flags: secret args only when untainted

#### SetAutoFocus
```lua
SetAutoFocus(autoFocus: bool)
```
Flags: secret args only when untainted

#### SetBlinkSpeed
```lua
SetBlinkSpeed(cursorBlinkSpeedSec: number)
```
Flags: secret args only when untainted

#### SetCountInvisibleLetters
```lua
SetCountInvisibleLetters(countInvisibleLetters: bool)
```
Flags: secret args only when untainted

#### SetCursorPosition
```lua
SetCursorPosition(cursorPosition: number)
```
Flags: secret args only when untainted

#### SetEnabled
```lua
SetEnabled(enabled: bool)
```
Flags: secret args only when untainted

#### SetFocus
```lua
SetFocus()
```

#### SetFont
```lua
SetFont(fontFile: cstring, height: uiFontHeight, flags: TBFFlags) -> success: bool
```
Flags: secret args only when untainted

#### SetFontObject
```lua
SetFontObject(font: SimpleFont)
```
Flags: secret args only when untainted

#### SetHighlightColor
```lua
SetHighlightColor(colorR: number, colorG: number, colorB: number, a: SingleColorValue?)
```
Flags: secret args only when untainted

#### SetHistoryLines
```lua
SetHistoryLines(numHistoryLines: number)
```
Flags: secret args only when untainted

#### SetIndentedWordWrap
```lua
SetIndentedWordWrap(isIndented: bool)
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

#### SetMaxBytes
```lua
SetMaxBytes(maxBytes: number)
```
Flags: secret args only when untainted

#### SetMaxLetters
```lua
SetMaxLetters(maxLetters: number)
```
Flags: secret args only when untainted

#### SetMultiLine
```lua
SetMultiLine(multiline: bool)
```
Flags: secret args only when untainted

#### SetNumber
```lua
SetNumber(number: number)
```
Flags: secret args only when untainted

#### SetNumeric
```lua
SetNumeric(isNumeric: bool)
```
Flags: secret args only when untainted

#### SetNumericFullRange
```lua
SetNumericFullRange(isNumeric: bool)
```
Flags: secret args only when untainted

#### SetPassword
```lua
SetPassword(isPassword: bool)
```
Flags: secret args only when untainted

#### SetSecureText
```lua
SetSecureText(isSecure: bool)
```
Flags: secret args only when untainted

#### SetSecurityDisablePaste
```lua
SetSecurityDisablePaste()
```

#### SetSecurityDisableSetText
```lua
SetSecurityDisableSetText()
```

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
SetSpacing(fontHeight: uiUnit)
```
Flags: secret args only when untainted

#### SetText
```lua
SetText(text: cstring)
```
Flags: secret args only when untainted

#### SetTextColor
```lua
SetTextColor(colorR: number, colorG: number, colorB: number, a: SingleColorValue?)
```
Flags: secret args only when untainted

#### SetTextInsets
```lua
SetTextInsets(left: uiUnit, right: uiUnit, top: uiUnit, bottom: uiUnit)
```
Flags: secret args only when untainted

#### SetVisibleTextByteLimit
```lua
SetVisibleTextByteLimit(maxVisibleBytes: number)
```
Flags: secret args only when untainted

#### ToggleInputLanguage
```lua
ToggleInputLanguage()
```

