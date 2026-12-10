# SimpleMessageFrameAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `AddMessage(text, colorR, colorG, colorB, [a], [messageID])` |  | ✅ | ✅ |  |
| `Clear()` |  | ✅ | ✅ |  |
| `GetFadeDuration()` | fadeDurationSeconds | ✅ | ✅ |  |
| `GetFadePower()` | fadePower | ✅ | ✅ |  |
| `GetFading()` | isFading | ✅ | ✅ |  |
| `GetFont()` | fontFile, height, flags | ✅ | ✅ |  |
| `GetFontObject()` | font | ✅ | ✅ |  |
| `GetFontStringByID(messageID)` | fontString | ✅ | ✅ |  |
| `GetIndentedWordWrap()` | wordWrap | ✅ | ✅ |  |
| `GetInsertMode()` | mode | ✅ | ✅ |  |
| `GetJustifyH()` | justifyH | ✅ | ✅ |  |
| `GetJustifyV()` | justifyV | ✅ | ✅ |  |
| `GetShadowColor()` | colorR, colorG, colorB, colorA | ✅ | ✅ |  |
| `GetShadowOffset()` | offsetX, offsetY | ✅ | ✅ |  |
| `GetSpacing()` | spacing | ✅ | ✅ |  |
| `GetTextColor()` | colorR, colorG, colorB, colorA | ✅ | ✅ |  |
| `GetTimeVisible()` | timeVisibleSeconds | ✅ | ✅ |  |
| `HasMessageByID(messageID)` | hasMessage | ✅ | ✅ |  |
| `ResetMessageFadeByID(messageID)` |  | ✅ | ✅ |  |
| `SetFadeDuration(fadeDurationSeconds)` |  | ✅ | ✅ |  |
| `SetFadePower(fadePower)` |  | ✅ | ✅ |  |
| `SetFading(fading)` |  | ✅ | ✅ |  |
| `SetFont(fontFile, height, flags)` |  | ✅ | ✅ |  |
| `SetFontObject(font)` |  | ✅ | ✅ |  |
| `SetIndentedWordWrap(wordWrap)` |  | ✅ | ✅ |  |
| `SetInsertMode(mode)` |  | ✅ | ✅ |  |
| `SetJustifyH(justifyH)` |  | ✅ | ✅ |  |
| `SetJustifyV(justifyV)` |  | ✅ | ✅ |  |
| `SetShadowColor(colorR, colorG, colorB, [a])` |  | ✅ | ✅ |  |
| `SetShadowOffset(offsetX, offsetY)` |  | ✅ | ✅ |  |
| `SetSpacing(spacing)` |  | ✅ | ✅ |  |
| `SetTextColor(colorR, colorG, colorB, [a])` |  | ✅ | ✅ |  |
| `SetTimeVisible(timeVisibleSeconds)` |  | ✅ | ✅ |  |

### Signatures

#### AddMessage
```lua
AddMessage(text: cstring, colorR: number, colorG: number, colorB: number, a: SingleColorValue?, messageID: number?)
```
Flags: secret args only when untainted

#### Clear
```lua
Clear()
```

#### GetFadeDuration
```lua
GetFadeDuration() -> fadeDurationSeconds: number
```

#### GetFadePower
```lua
GetFadePower() -> fadePower: number
```

#### GetFading
```lua
GetFading() -> isFading: bool
```

#### GetFont
```lua
GetFont() -> fontFile: cstring, height: uiFontHeight, flags: TBFFlags
```

#### GetFontObject
```lua
GetFontObject() -> font: SimpleFont
```

#### GetFontStringByID
```lua
GetFontStringByID(messageID: number) -> fontString: SimpleFontString
```
Flags: secret args only when untainted

#### GetIndentedWordWrap
```lua
GetIndentedWordWrap() -> wordWrap: bool
```

#### GetInsertMode
```lua
GetInsertMode() -> mode: InsertMode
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

#### GetTimeVisible
```lua
GetTimeVisible() -> timeVisibleSeconds: number
```

#### HasMessageByID
```lua
HasMessageByID(messageID: number) -> hasMessage: bool
```
Flags: secret args only when untainted

#### ResetMessageFadeByID
```lua
ResetMessageFadeByID(messageID: number)
```
Flags: secret args only when untainted

#### SetFadeDuration
```lua
SetFadeDuration(fadeDurationSeconds: number)
```
Flags: secret args only when untainted

#### SetFadePower
```lua
SetFadePower(fadePower: number)
```
Flags: secret args only when untainted

#### SetFading
```lua
SetFading(fading: bool)
```
Flags: secret args only when untainted

#### SetFont
```lua
SetFont(fontFile: cstring, height: uiFontHeight, flags: TBFFlags)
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

#### SetInsertMode
```lua
SetInsertMode(mode: InsertMode)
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

#### SetTimeVisible
```lua
SetTimeVisible(timeVisibleSeconds: number)
```
Flags: secret args only when untainted

