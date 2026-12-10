# FrameAPICooldown (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `Clear()` |  | ✅ | ✅ | protected |
| `GetCooldownDisplayDuration()` | duration | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Cooldown |
| `GetCooldownDuration()` | duration | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Cooldown |
| `GetCooldownTimes()` | start, duration | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Cooldown |
| `GetCountdownAbbrevThreshold()` | seconds | ✅ | ✅ |  |
| `GetCountdownFontString()` | countdownString | ✅ | ✅ |  |
| `GetCountdownFormatter()` | formatter | ✅ | ✅ |  |
| `GetCountdownMillisecondsThreshold()` | seconds | ✅ | ✅ |  |
| `GetDrawBling()` | drawBling | ✅ | ✅ | secret for aspect: Enum.SecretAspect.CooldownStyle |
| `GetDrawEdge()` | drawEdge | ✅ | ✅ | secret for aspect: Enum.SecretAspect.CooldownStyle |
| `GetDrawSwipe()` | drawSwipe | ✅ | ✅ | secret for aspect: Enum.SecretAspect.CooldownStyle |
| `GetEdgeScale()` | edgeScale | ✅ | ✅ |  |
| `GetHideCountdownNumbers()` | hideNumbers | ✅ | ✅ |  |
| `GetMinimumCountdownDuration()` | milliseconds | ✅ | ✅ |  |
| `GetReverse()` | reverse | ✅ | ✅ |  |
| `GetRotation()` | rotationRadians | ✅ | ✅ |  |
| `GetUseAuraDisplayTime()` | useAuraDisplayTime | ✅ | ✅ |  |
| `IsPaused()` | isPaused | ✅ | ✅ |  |
| `Pause()` |  | ✅ | ✅ |  |
| `Resume()` |  | ✅ | ✅ |  |
| `SetBlingTexture(texture, colorR, colorG, colorB, colorA)` |  | ✅ | ✅ |  |
| `SetCooldown(start, duration, modRate)` |  | ✅ | ✅ | protected |
| `SetCooldownDuration(duration, modRate)` |  | ✅ | ✅ | protected |
| `SetCooldownFromDurationObject(duration, clearIfZero)` |  | ✅ | ✅ | protected |
| `SetCooldownFromExpirationTime(expirationTime, duration, modRate)` |  | ✅ | ✅ | protected |
| `SetCooldownUNIX(start, duration, modRate)` |  | ✅ | ✅ | protected |
| `SetCountdownAbbrevThreshold(seconds)` |  | ✅ | ✅ |  |
| `SetCountdownFont(fontName)` |  | ✅ | ✅ |  |
| `SetCountdownFormatter([formatter])` |  | ✅ | ✅ |  |
| `SetCountdownMillisecondsThreshold(seconds)` |  | ✅ | ✅ |  |
| `SetDrawBling(drawBling)` |  | ✅ | ✅ | secret args ok |
| `SetDrawEdge(drawEdge)` |  | ✅ | ✅ | secret args ok |
| `SetDrawSwipe(drawSwipe)` |  | ✅ | ✅ | secret args ok |
| `SetEdgeColor(colorR, colorG, colorB, [a])` |  | ✅ | ✅ | secret args ok |
| `SetEdgeScale(scale)` |  | ✅ | ✅ |  |
| `SetEdgeTexture(texture, colorR, colorG, colorB, colorA)` |  | ✅ | ✅ |  |
| `SetHideCountdownNumbers(hideNumbers)` |  | ✅ | ✅ |  |
| `SetMinimumCountdownDuration(milliseconds)` |  | ✅ | ✅ |  |
| `SetPaused(paused)` |  | ✅ | ✅ |  |
| `SetReverse(reverse)` |  | ✅ | ✅ |  |
| `SetRotation(rotationRadians)` |  | ✅ | ✅ |  |
| `SetSwipeColor(colorR, colorG, colorB, [a])` |  | ✅ | ✅ | secret args ok |
| `SetSwipeTexture([texture], colorR, colorG, colorB, colorA)` |  | ✅ | ✅ |  |
| `SetTexCoordRange(low, high)` |  | ✅ | ✅ |  |
| `SetUseAuraDisplayTime(useAuraDisplayTime)` |  | ✅ | ✅ |  |
| `SetUseCircularEdge(useCircularEdge)` |  | ✅ | ✅ |  |

### Signatures

#### Clear
```lua
Clear()
```
Flags: protected

#### GetCooldownDisplayDuration
> The returned duration unit is milliseconds, unaffected by modRate.
```lua
GetCooldownDisplayDuration() -> duration: number
```
Flags: secret for aspect: Enum.SecretAspect.Cooldown

#### GetCooldownDuration
> The returned duration unit is milliseconds and is multiplied by the modRate.
```lua
GetCooldownDuration() -> duration: number
```
Flags: secret for aspect: Enum.SecretAspect.Cooldown

#### GetCooldownTimes
```lua
GetCooldownTimes() -> start: number, duration: number
```
Flags: secret for aspect: Enum.SecretAspect.Cooldown

#### GetCountdownAbbrevThreshold
> Returns the threshold below which cooldown numbers are displayed as an abbreviated form without a unit suffix (eg. '1:31').
```lua
GetCountdownAbbrevThreshold() -> seconds: Seconds
```

#### GetCountdownFontString
```lua
GetCountdownFontString() -> countdownString: SimpleFontString
```

#### GetCountdownFormatter
```lua
GetCountdownFormatter() -> formatter: NumericFormatter?
```

#### GetCountdownMillisecondsThreshold
> Returns the threshold below which cooldown numbers are displayed as a decimal value with one place for milliseconds (eg. '8.7').
```lua
GetCountdownMillisecondsThreshold() -> seconds: Seconds
```

#### GetDrawBling
```lua
GetDrawBling() -> drawBling: bool
```
Flags: secret for aspect: Enum.SecretAspect.CooldownStyle

#### GetDrawEdge
```lua
GetDrawEdge() -> drawEdge: bool
```
Flags: secret for aspect: Enum.SecretAspect.CooldownStyle

#### GetDrawSwipe
```lua
GetDrawSwipe() -> drawSwipe: bool
```
Flags: secret for aspect: Enum.SecretAspect.CooldownStyle

#### GetEdgeScale
```lua
GetEdgeScale() -> edgeScale: number
```

#### GetHideCountdownNumbers
```lua
GetHideCountdownNumbers() -> hideNumbers: bool
```

#### GetMinimumCountdownDuration
```lua
GetMinimumCountdownDuration() -> milliseconds: Milliseconds
```

#### GetReverse
```lua
GetReverse() -> reverse: bool
```

#### GetRotation
```lua
GetRotation() -> rotationRadians: number
```

#### GetUseAuraDisplayTime
```lua
GetUseAuraDisplayTime() -> useAuraDisplayTime: bool
```

#### IsPaused
```lua
IsPaused() -> isPaused: bool
```

#### Pause
```lua
Pause()
```

#### Resume
```lua
Resume()
```

#### SetBlingTexture
```lua
SetBlingTexture(texture: FileAsset, colorR: number, colorG: number, colorB: number, colorA: number)
```
Flags: secret args only when untainted

#### SetCooldown
```lua
SetCooldown(start: Seconds, duration: Seconds, modRate: number)
```
Flags: protected, secret args only when untainted

#### SetCooldownDuration
```lua
SetCooldownDuration(duration: Seconds, modRate: number)
```
Flags: protected, secret args only when untainted

#### SetCooldownFromDurationObject
```lua
SetCooldownFromDurationObject(duration: LuaDurationObject, clearIfZero: bool)
```
Flags: protected, secret args only when untainted

#### SetCooldownFromExpirationTime
```lua
SetCooldownFromExpirationTime(expirationTime: Seconds, duration: Seconds, modRate: number)
```
Flags: protected, secret args only when untainted

#### SetCooldownUNIX
```lua
SetCooldownUNIX(start: number, duration: number, modRate: number)
```
Flags: protected, secret args only when untainted

#### SetCountdownAbbrevThreshold
> Sets the threshold below which cooldown numbers are displayed as an abbreviated form without a unit suffix (eg. '1:31').
```lua
SetCountdownAbbrevThreshold(seconds: Seconds)
```
Flags: secret args only when untainted

#### SetCountdownFont
```lua
SetCountdownFont(fontName: cstring)
```
Flags: secret args only when untainted

#### SetCountdownFormatter
```lua
SetCountdownFormatter(formatter: NumericFormatter?)
```
Flags: secret args only when untainted

#### SetCountdownMillisecondsThreshold
> Sets the threshold below which cooldown numbers are displayed as a decimal value with one place for milliseconds (eg. '8.7').
```lua
SetCountdownMillisecondsThreshold(seconds: Seconds)
```
Flags: secret args only when untainted

#### SetDrawBling
```lua
SetDrawBling(drawBling: bool)
```
Flags: secret args ok

#### SetDrawEdge
```lua
SetDrawEdge(drawEdge: bool)
```
Flags: secret args ok

#### SetDrawSwipe
```lua
SetDrawSwipe(drawSwipe: bool)
```
Flags: secret args ok

#### SetEdgeColor
```lua
SetEdgeColor(colorR: number, colorG: number, colorB: number, a: SingleColorValue?)
```
Flags: secret args ok

#### SetEdgeScale
```lua
SetEdgeScale(scale: number)
```
Flags: secret args only when untainted

#### SetEdgeTexture
```lua
SetEdgeTexture(texture: FileAsset, colorR: number, colorG: number, colorB: number, colorA: number)
```
Flags: secret args only when untainted

#### SetHideCountdownNumbers
```lua
SetHideCountdownNumbers(hideNumbers: bool)
```
Flags: secret args only when untainted

#### SetMinimumCountdownDuration
> Controls the minimum duration above which countdown text will be shown. This is applied based upon the total duration of the cooldown, not the remaining duration as it ticks down.
```lua
SetMinimumCountdownDuration(milliseconds: Milliseconds)
```
Flags: secret args only when untainted

#### SetPaused
```lua
SetPaused(paused: bool)
```
Flags: secret args only when untainted

#### SetReverse
```lua
SetReverse(reverse: bool)
```
Flags: secret args only when untainted

#### SetRotation
```lua
SetRotation(rotationRadians: number)
```
Flags: secret args only when untainted

#### SetSwipeColor
```lua
SetSwipeColor(colorR: number, colorG: number, colorB: number, a: SingleColorValue?)
```
Flags: secret args ok

#### SetSwipeTexture
```lua
SetSwipeTexture(texture: FileAsset?, colorR: number, colorG: number, colorB: number, colorA: number)
```
Flags: secret args only when untainted

#### SetTexCoordRange
```lua
SetTexCoordRange(low: Vector2DMixin, high: Vector2DMixin)
```
Flags: secret args only when untainted

#### SetUseAuraDisplayTime
> Aura durations are displayed slightly differently than cooldown durations. Setting this to true will adjust the display logic to stay in sync with aura timers.
```lua
SetUseAuraDisplayTime(useAuraDisplayTime: bool)
```
Flags: secret args only when untainted

#### SetUseCircularEdge
```lua
SetUseCircularEdge(useCircularEdge: bool)
```
Flags: secret args only when untainted

