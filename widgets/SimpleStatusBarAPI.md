# SimpleStatusBarAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetFillStyle()` | fillStyle | ✅ | ✅ |  |
| `GetInterpolatedValue()` | value | ✅ | ✅ | secret for aspect: Enum.SecretAspect.BarValue |
| `GetMinMaxValues()` | minValue, maxValue | ✅ | ✅ | secret for aspect: Enum.SecretAspect.BarValue |
| `GetOrientation()` | orientation | ✅ | ✅ |  |
| `GetRenderMode()` | renderMode | ✅ | ✅ |  |
| `GetReverseFill()` | isReverseFill | ✅ | ✅ |  |
| `GetRotatesTexture()` | rotatesTexture | ✅ | ✅ |  |
| `GetStatusBarColor()` | colorR, colorG, colorB, colorA | ✅ | ✅ | secret for aspect: Enum.SecretAspect.VertexColor, Enum.SecretAspect.Alpha |
| `GetStatusBarDesaturation()` | desaturation | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Desaturation |
| `GetStatusBarTexture()` | texture | ✅ | ✅ |  |
| `GetTimerDuration()` | duration | ✅ | ✅ |  |
| `GetValue()` | value | ✅ | ✅ | secret for aspect: Enum.SecretAspect.BarValue |
| `IsInterpolating()` | isInterpolating | ✅ | ✅ | secret for aspect: Enum.SecretAspect.BarValue |
| `IsStatusBarDesaturated()` | desaturated | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Desaturation |
| `SetColorFill(colorR, colorG, colorB, [a])` |  | ✅ | ✅ |  |
| `SetFillStyle(fillStyle)` |  | ✅ | ✅ |  |
| `SetMinMaxValues(minValue, maxValue, interpolation)` |  | ✅ | ✅ | secret args ok |
| `SetOrientation(orientation)` |  | ✅ | ✅ |  |
| `SetRenderMode(renderMode)` |  | ✅ | ✅ |  |
| `SetReverseFill(isReverseFill)` |  | ✅ | ✅ |  |
| `SetRotatesTexture(rotatesTexture)` |  | ✅ | ✅ |  |
| `SetStatusBarColor(colorR, colorG, colorB, [a])` |  | ✅ | ✅ | secret args ok |
| `SetStatusBarDesaturated(desaturated)` |  | ✅ | ✅ | secret args ok |
| `SetStatusBarDesaturation(desaturation)` |  | ✅ | ✅ | secret args ok |
| `SetStatusBarTexture(asset)` | success | ✅ | ✅ |  |
| `SetTimerDuration(duration, interpolation, direction)` |  | ✅ | ✅ |  |
| `SetToTargetValue()` |  | ✅ | ✅ |  |
| `SetValue(value, interpolation)` |  | ✅ | ✅ | secret args ok |

### Signatures

#### GetFillStyle
```lua
GetFillStyle() -> fillStyle: StatusBarFillStyle
```

#### GetInterpolatedValue
> Returns the current interpolated value displayed by the bar.
```lua
GetInterpolatedValue() -> value: number
```
Flags: secret for aspect: Enum.SecretAspect.BarValue

#### GetMinMaxValues
```lua
GetMinMaxValues() -> minValue: number, maxValue: number
```
Flags: secret for aspect: Enum.SecretAspect.BarValue

#### GetOrientation
```lua
GetOrientation() -> orientation: Orientation
```

#### GetRenderMode
```lua
GetRenderMode() -> renderMode: StatusBarRenderMode
```

#### GetReverseFill
```lua
GetReverseFill() -> isReverseFill: bool
```

#### GetRotatesTexture
```lua
GetRotatesTexture() -> rotatesTexture: bool
```

#### GetStatusBarColor
```lua
GetStatusBarColor() -> colorR: number, colorG: number, colorB: number, colorA: number
```
Flags: secret for aspect: Enum.SecretAspect.VertexColor, Enum.SecretAspect.Alpha

#### GetStatusBarDesaturation
```lua
GetStatusBarDesaturation() -> desaturation: normalizedValue
```
Flags: secret for aspect: Enum.SecretAspect.Desaturation

#### GetStatusBarTexture
```lua
GetStatusBarTexture() -> texture: SimpleTexture
```

#### GetTimerDuration
```lua
GetTimerDuration() -> duration: LuaDurationObject
```

#### GetValue
```lua
GetValue() -> value: number
```
Flags: secret for aspect: Enum.SecretAspect.BarValue

#### IsInterpolating
> Returns true if the status bar is currently interpolating toward a target value.
```lua
IsInterpolating() -> isInterpolating: bool
```
Flags: secret for aspect: Enum.SecretAspect.BarValue

#### IsStatusBarDesaturated
```lua
IsStatusBarDesaturated() -> desaturated: bool
```
Flags: secret for aspect: Enum.SecretAspect.Desaturation

#### SetColorFill
```lua
SetColorFill(colorR: number, colorG: number, colorB: number, a: SingleColorValue?)
```
Flags: secret args only when untainted

#### SetFillStyle
```lua
SetFillStyle(fillStyle: StatusBarFillStyle)
```
Flags: secret args only when untainted

#### SetMinMaxValues
```lua
SetMinMaxValues(minValue: number, maxValue: number, interpolation: StatusBarInterpolation)
```
Flags: secret args ok

#### SetOrientation
```lua
SetOrientation(orientation: Orientation)
```
Flags: secret args only when untainted

#### SetRenderMode
```lua
SetRenderMode(renderMode: StatusBarRenderMode)
```
Flags: secret args only when untainted

#### SetReverseFill
```lua
SetReverseFill(isReverseFill: bool)
```
Flags: secret args only when untainted

#### SetRotatesTexture
```lua
SetRotatesTexture(rotatesTexture: bool)
```
Flags: secret args only when untainted

#### SetStatusBarColor
```lua
SetStatusBarColor(colorR: number, colorG: number, colorB: number, a: SingleColorValue?)
```
Flags: secret args ok

#### SetStatusBarDesaturated
```lua
SetStatusBarDesaturated(desaturated: bool)
```
Flags: secret args ok

#### SetStatusBarDesaturation
```lua
SetStatusBarDesaturation(desaturation: normalizedValue)
```
Flags: secret args ok

#### SetStatusBarTexture
```lua
SetStatusBarTexture(asset: TextureAsset) -> success: bool
```
Flags: secret args only when untainted

#### SetTimerDuration
```lua
SetTimerDuration(duration: LuaDurationObject, interpolation: StatusBarInterpolation, direction: StatusBarTimerDirection)
```
Flags: secret args only when untainted

#### SetToTargetValue
> Immediately finishes any interpolation of the bar and snaps it to the target value.
```lua
SetToTargetValue()
```

#### SetValue
```lua
SetValue(value: number, interpolation: StatusBarInterpolation)
```
Flags: secret args ok

