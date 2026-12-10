# FrameAPITooltip (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `AddFontStrings(leftFontString, rightFontString)` |  |  |
| `ClearPadding()` |  |  |
| `GetLeftLine(line)` | leftFontString |  |
| `GetMinimumWidth()` | width, forced | secret for aspect: Enum.SecretAspect.MinimumWidth |
| `GetPadding()` | right, bottom, left, top | secret for aspect: Enum.SecretAspect.Padding |
| `GetRightLine(line)` | rightFontString |  |
| `SetMinimumWidth(width, force)` |  |  |
| `SetPadding(right, bottom, [left], [top])` |  |  |
| `SetText(text, colorR, colorG, colorB, alpha, wrap)` |  | secret args ok |

### Signatures

#### AddFontStrings
```lua
AddFontStrings(leftFontString: SimpleFontString, rightFontString: SimpleFontString)
```
Flags: secret args only when untainted

#### ClearPadding
> Set all padding values to 0.0 and remove the Padding SecretAspect.
```lua
ClearPadding()
```

#### GetLeftLine
```lua
GetLeftLine(line: luaIndex) -> leftFontString: SimpleFontString
```
Flags: secret args only when untainted

#### GetMinimumWidth
```lua
GetMinimumWidth() -> width: number, forced: bool
```
Flags: secret for aspect: Enum.SecretAspect.MinimumWidth

#### GetPadding
```lua
GetPadding() -> right: number, bottom: number, left: number, top: number
```
Flags: secret for aspect: Enum.SecretAspect.Padding

#### GetRightLine
```lua
GetRightLine(line: luaIndex) -> rightFontString: SimpleFontString
```
Flags: secret args only when untainted

#### SetMinimumWidth
```lua
SetMinimumWidth(width: number, force: bool)
```
Flags: secret args only when untainted

#### SetPadding
```lua
SetPadding(right: number, bottom: number, left: number?, top: number?)
```
Flags: secret args only when untainted

#### SetText
```lua
SetText(text: cstring, colorR: number, colorG: number, colorB: number, alpha: number, wrap: bool)
```
Flags: secret args ok

