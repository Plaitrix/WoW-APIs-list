# DurationTextBindingObjectAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `Assign(other)` |  | ✅ | ✅ |  |
| `CanFormatText()` | canFormatText | ✅ | ✅ |  |
| `CanUpdateFontString()` | canUpdateText | ✅ | ✅ |  |
| `ClearTextColorCurve()` |  | ✅ | ✅ |  |
| `Copy()` | copy | ✅ | ✅ | never secret |
| `Disable()` |  | ✅ | ✅ |  |
| `Enable()` |  | ✅ | ✅ |  |
| `GetDuration()` | duration | ✅ | ✅ |  |
| `GetExpiredText()` | text | ✅ | ✅ |  |
| `GetFontString()` | fontString | ✅ | ✅ |  |
| `GetFormattedText()` | text | ✅ | ✅ |  |
| `GetFormattedTextColor()` | color | ✅ | ✅ |  |
| `GetTextColorCurve()` | curve, property | ✅ | ✅ |  |
| `GetTimeModifier()` | modifier | ✅ | ✅ |  |
| `GetUpdateInterval()` | updateInterval | ✅ | ✅ |  |
| `GetZeroDurationText()` | text | ✅ | ✅ |  |
| `HasSecretValues()` | hasSecretValues | ✅ | ✅ | never secret |
| `IsEnabled()` | enabled | ✅ | ✅ |  |
| `SetDuration(duration)` |  | ✅ | ✅ |  |
| `SetEnabled(enabled)` |  | ✅ | ✅ |  |
| `SetExpiredText([text])` |  | ✅ | ✅ |  |
| `SetFontString(fontString)` |  | ✅ | ✅ |  |
| `SetFormatter(formatter)` |  | ✅ | ✅ |  |
| `SetTextColorCurve(curve, property)` |  | ✅ | ✅ |  |
| `SetTextFormat(formatString, components)` |  | ✅ | ✅ |  |
| `SetTimeModifier(modifier)` |  | ✅ | ✅ |  |
| `SetToDefaults()` |  | ✅ | ✅ |  |
| `SetUpdateInterval(updateInterval)` |  | ✅ | ✅ |  |
| `SetZeroDurationText([text])` |  | ✅ | ✅ |  |
| `UpdateFontString()` |  | ✅ | ✅ |  |

### Signatures

#### Assign
> Copies another duration text binding and assigns it to this one.
```lua
Assign(other: DurationTextBinding)
```
Flags: secret args only when untainted

#### CanFormatText
> Returns true if this binding has enough configuration to produce formatted text.
```lua
CanFormatText() -> canFormatText: bool
```

#### CanUpdateFontString
> Returns true if this binding has enough configuration to update its font string with formatted text.
```lua
CanUpdateFontString() -> canUpdateText: bool
```

#### ClearTextColorCurve
> Clears the text color curve used by this binding.
```lua
ClearTextColorCurve()
```

#### Copy
> Returns a copy of this duration text binding.
```lua
Copy() -> copy: DurationTextBinding
```
Flags: never secret

#### Disable
> Disables automatic updates for this duration text binding.
```lua
Disable()
```

#### Enable
> Enables automatic updates for this duration text binding.
```lua
Enable()
```

#### GetDuration
> Returns the duration object used by this duration text binding.
```lua
GetDuration() -> duration: LuaDurationObject?
```

#### GetExpiredText
> Returns the text shown when the duration has fully expired.
```lua
GetExpiredText() -> text: string?
```

#### GetFontString
> Returns the font string updated by this duration text binding.
```lua
GetFontString() -> fontString: SimpleFontString?
```

#### GetFormattedText
> Returns the text that would currently be assigned to the configured font string.
```lua
GetFormattedText() -> text: string
```

#### GetFormattedTextColor
> Returns the text color that would currently be assigned to the configured font string.
```lua
GetFormattedTextColor() -> color: ColorMixin
```

#### GetTextColorCurve
> Returns the text color curve used by this binding.
```lua
GetTextColorCurve() -> curve: LuaColorCurveObject, property: DurationTextBindingProperty
```

#### GetTimeModifier
> Returns the time modifier used when sampling duration values for this binding.
```lua
GetTimeModifier() -> modifier: DurationTimeModifier
```

#### GetUpdateInterval
> Returns the minimum number of seconds between automatic text updates. A value of zero updates every game tick.
```lua
GetUpdateInterval() -> updateInterval: number
```

#### GetZeroDurationText
> Returns the text shown when the duration is not configured, or represents a zero-duration time span.
```lua
GetZeroDurationText() -> text: string?
```

#### HasSecretValues
> Returns true if the duration text binding has been configured with any secret values.
```lua
HasSecretValues() -> hasSecretValues: bool
```
Flags: never secret

#### IsEnabled
> Returns true if this duration text binding updates its font string automatically.
```lua
IsEnabled() -> enabled: bool
```

#### SetDuration
> Configures the duration object used by this duration text binding.
```lua
SetDuration(duration: LuaDurationObject)
```
Flags: secret args only when untainted

#### SetEnabled
> Configures whether this duration text binding updates its font string automatically.
```lua
SetEnabled(enabled: bool)
```
Flags: secret args only when untainted

#### SetExpiredText
> Configures the text shown when the duration has fully expired.
```lua
SetExpiredText(text: string?)
```
Flags: secret args only when untainted

#### SetFontString
> Configures the font string updated by this duration text binding.
```lua
SetFontString(fontString: SimpleFontString)
```
Flags: secret args only when untainted

#### SetFormatter
> Configures the text format used by this duration text binding to display the remaining duration using the supplied formatter.
```lua
SetFormatter(formatter: NumericFormatter)
```
Flags: secret args only when untainted

#### SetTextColorCurve
> Configures this duration text binding to adjust fontstring text color by evaluating a duration property through a curve.
```lua
SetTextColorCurve(curve: LuaColorCurveObject, property: DurationTextBindingProperty)
```
Flags: secret args only when untainted

#### SetTextFormat
> Configures the text format used by this duration text binding. The format string may contain '{}' placeholders, each of which is substituted by the corresponding component in the supplied array.
```lua
SetTextFormat(formatString: stringView, components: DurationTextBindingFormatComponent[])
```
Flags: secret args only when untainted

#### SetTimeModifier
> Configures the time modifier used when sampling duration values for this binding.
```lua
SetTimeModifier(modifier: DurationTimeModifier)
```
Flags: secret args only when untainted

#### SetToDefaults
> Resets this duration text binding to its default state, clearing the configured font string, duration, format, formatter, and fallback text.
```lua
SetToDefaults()
```

#### SetUpdateInterval
> Configures the minimum number of seconds between automatic text updates. A value of zero updates every game tick.
```lua
SetUpdateInterval(updateInterval: number)
```
Flags: secret args only when untainted

#### SetZeroDurationText
> Configures the text shown when the duration is not configured, or represents a zero-duration time span.
```lua
SetZeroDurationText(text: string?)
```
Flags: secret args only when untainted

#### UpdateFontString
> Immediately updates the configured font string from the current duration state.
```lua
UpdateFontString()
```

