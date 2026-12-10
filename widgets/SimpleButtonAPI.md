# SimpleButtonAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `ClearDisabledTexture()` |  | ✅ | ✅ |  |
| `ClearHighlightTexture()` |  | ✅ | ✅ |  |
| `ClearNormalTexture()` |  | ✅ | ✅ |  |
| `ClearPushedTexture()` |  | ✅ | ✅ |  |
| `Click(button, isDown)` |  | ✅ | ✅ | no secret args |
| `Disable()` |  | ✅ | ✅ | protected |
| `Enable()` |  | ✅ | ✅ | protected |
| `GetButtonState()` | buttonState | ✅ | ✅ | secret for aspect: Enum.SecretAspect.ButtonState |
| `GetDisabledFontObject()` | font | ✅ | ✅ |  |
| `GetDisabledTexture()` | texture | ✅ | ✅ |  |
| `GetFontString()` | fontString | ✅ | ✅ |  |
| `GetHighlightFontObject()` | font | ✅ | ✅ |  |
| `GetHighlightTexture()` | texture | ✅ | ✅ |  |
| `GetMotionScriptsWhileDisabled()` | motionScriptsWhileDisabled | ✅ | ✅ |  |
| `GetNormalFontObject()` | font | ✅ | ✅ |  |
| `GetNormalTexture()` | texture | ✅ | ✅ |  |
| `GetPushedTextOffset()` | offsetX, offsetY | ✅ | ✅ |  |
| `GetPushedTexture()` | texture | ✅ | ✅ |  |
| `GetText()` | text | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Text |
| `GetTextHeight()` | height | ✅ | ✅ |  |
| `GetTextWidth()` | width | ✅ | ✅ |  |
| `IsEnabled()` | isEnabled | ✅ | ✅ | secret for aspect: Enum.SecretAspect.ButtonState |
| `RegisterForClicks(buttons)` |  | ✅ | ✅ | no secret args, protected |
| `RegisterForMouse(buttons)` |  | ✅ | ✅ | no secret args, protected |
| `SetButtonState(buttonState, lock)` |  | ✅ | ✅ |  |
| `SetDisabledAtlas(atlas)` |  | ✅ | ✅ |  |
| `SetDisabledFontObject(font)` |  | ✅ | ✅ |  |
| `SetDisabledTexture(asset)` |  | ✅ | ✅ |  |
| `SetEnabled(enabled)` |  | ✅ | ✅ | protected |
| `SetFontString(fontString)` |  | ✅ | ✅ |  |
| `SetFormattedText(text)` |  | ✅ | ✅ |  |
| `SetHighlightAtlas(atlas, [blendMode])` |  | ✅ | ✅ |  |
| `SetHighlightFontObject(font)` |  | ✅ | ✅ |  |
| `SetHighlightTexture(asset, [blendMode])` |  | ✅ | ✅ |  |
| `SetMotionScriptsWhileDisabled(motionScriptsWhileDisabled)` |  | ✅ | ✅ |  |
| `SetNormalAtlas(atlas)` |  | ✅ | ✅ |  |
| `SetNormalFontObject(font)` |  | ✅ | ✅ |  |
| `SetNormalTexture(asset)` |  | ✅ | ✅ |  |
| `SetPushedAtlas(atlas)` |  | ✅ | ✅ |  |
| `SetPushedTextOffset(offsetX, offsetY)` |  | ✅ | ✅ |  |
| `SetPushedTexture(asset)` |  | ✅ | ✅ |  |
| `SetText(text)` |  | ✅ | ✅ |  |

### Signatures

#### ClearDisabledTexture
```lua
ClearDisabledTexture()
```

#### ClearHighlightTexture
```lua
ClearHighlightTexture()
```

#### ClearNormalTexture
```lua
ClearNormalTexture()
```

#### ClearPushedTexture
```lua
ClearPushedTexture()
```

#### Click
```lua
Click(button: cstring, isDown: bool)
```
Flags: no secret args

#### Disable
```lua
Disable()
```
Flags: protected

#### Enable
```lua
Enable()
```
Flags: protected

#### GetButtonState
```lua
GetButtonState() -> buttonState: SimpleButtonStateToken
```
Flags: secret for aspect: Enum.SecretAspect.ButtonState

#### GetDisabledFontObject
```lua
GetDisabledFontObject() -> font: SimpleFont
```

#### GetDisabledTexture
```lua
GetDisabledTexture() -> texture: SimpleTexture
```

#### GetFontString
```lua
GetFontString() -> fontString: SimpleFontString
```

#### GetHighlightFontObject
```lua
GetHighlightFontObject() -> font: SimpleFont
```

#### GetHighlightTexture
```lua
GetHighlightTexture() -> texture: SimpleTexture
```

#### GetMotionScriptsWhileDisabled
```lua
GetMotionScriptsWhileDisabled() -> motionScriptsWhileDisabled: bool
```

#### GetNormalFontObject
```lua
GetNormalFontObject() -> font: SimpleFont
```

#### GetNormalTexture
```lua
GetNormalTexture() -> texture: SimpleTexture
```

#### GetPushedTextOffset
```lua
GetPushedTextOffset() -> offsetX: uiUnit, offsetY: uiUnit
```

#### GetPushedTexture
```lua
GetPushedTexture() -> texture: SimpleTexture
```

#### GetText
```lua
GetText() -> text: cstring
```
Flags: secret for aspect: Enum.SecretAspect.Text

#### GetTextHeight
```lua
GetTextHeight() -> height: uiUnit
```

#### GetTextWidth
```lua
GetTextWidth() -> width: uiUnit
```

#### IsEnabled
```lua
IsEnabled() -> isEnabled: bool
```
Flags: secret for aspect: Enum.SecretAspect.ButtonState

#### RegisterForClicks
```lua
RegisterForClicks(buttons: ClickButton)
```
Flags: no secret args, protected

#### RegisterForMouse
```lua
RegisterForMouse(buttons: ClickButton)
```
Flags: no secret args, protected

#### SetButtonState
```lua
SetButtonState(buttonState: SimpleButtonStateToken, lock: bool)
```
Flags: secret args only when untainted

#### SetDisabledAtlas
```lua
SetDisabledAtlas(atlas: textureAtlas)
```
Flags: secret args only when untainted

#### SetDisabledFontObject
```lua
SetDisabledFontObject(font: SimpleFont)
```
Flags: secret args only when untainted

#### SetDisabledTexture
```lua
SetDisabledTexture(asset: TextureAsset)
```
Flags: secret args only when untainted

#### SetEnabled
```lua
SetEnabled(enabled: bool)
```
Flags: protected, secret args only when untainted

#### SetFontString
```lua
SetFontString(fontString: SimpleFontString)
```
Flags: secret args only when untainted

#### SetFormattedText
```lua
SetFormattedText(text: cstring)
```
Flags: secret args only when untainted

#### SetHighlightAtlas
```lua
SetHighlightAtlas(atlas: textureAtlas, blendMode: BlendMode?)
```
Flags: secret args only when untainted

#### SetHighlightFontObject
```lua
SetHighlightFontObject(font: SimpleFont)
```
Flags: secret args only when untainted

#### SetHighlightTexture
```lua
SetHighlightTexture(asset: TextureAsset, blendMode: BlendMode?)
```
Flags: secret args only when untainted

#### SetMotionScriptsWhileDisabled
```lua
SetMotionScriptsWhileDisabled(motionScriptsWhileDisabled: bool)
```
Flags: secret args only when untainted

#### SetNormalAtlas
```lua
SetNormalAtlas(atlas: textureAtlas)
```
Flags: secret args only when untainted

#### SetNormalFontObject
```lua
SetNormalFontObject(font: SimpleFont)
```
Flags: secret args only when untainted

#### SetNormalTexture
```lua
SetNormalTexture(asset: TextureAsset)
```
Flags: secret args only when untainted

#### SetPushedAtlas
```lua
SetPushedAtlas(atlas: textureAtlas)
```
Flags: secret args only when untainted

#### SetPushedTextOffset
```lua
SetPushedTextOffset(offsetX: uiUnit, offsetY: uiUnit)
```
Flags: secret args only when untainted

#### SetPushedTexture
```lua
SetPushedTexture(asset: TextureAsset)
```
Flags: secret args only when untainted

#### SetText
```lua
SetText(text: cstring)
```
Flags: secret args only when untainted

