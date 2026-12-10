# SecondsFormatterAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `CanApproximate(seconds)` | canApproximate | ✅ | ✅ |  |
| `CanRoundUpIntervals()` | canRound | ✅ | ✅ |  |
| `CanRoundUpLastUnit()` | canRound | ✅ | ✅ |  |
| `EvaluateDesiredUnitCount(seconds)` | count | ✅ | ✅ |  |
| `EvaluateMaxInterval(seconds)` | interval | ✅ | ✅ |  |
| `EvaluateMinInterval(seconds)` | interval | ✅ | ✅ |  |
| `Format(seconds, [abbreviation])` | formattedSeconds | ✅ | ✅ |  |
| `FormatZero([abbreviation])` | formattedSeconds | ✅ | ✅ |  |
| `GetApproximationSeconds()` | approximationSeconds | ✅ | ✅ |  |
| `GetConvertToLower()` | convert | ✅ | ✅ |  |
| `GetDefaultAbbreviation()` | abbreviation | ✅ | ✅ |  |
| `GetDesiredUnitCount()` | count | ✅ | ✅ |  |
| `GetDesiredUnitCountCurve()` | curve | ✅ | ✅ |  |
| `GetMaxInterval()` | interval | ✅ | ✅ |  |
| `GetMaxIntervalCurve()` | curve | ✅ | ✅ |  |
| `GetMillisecondsThreshold()` | threshold | ✅ | ✅ |  |
| `GetMinInterval()` | interval | ✅ | ✅ |  |
| `GetMinIntervalCurve()` | curve | ✅ | ✅ |  |
| `GetRounding()` | rounding | ✅ | ✅ |  |
| `GetStripIntervalWhitespace()` | strip | ✅ | ✅ |  |
| `Reset()` |  | ✅ | ✅ |  |
| `SetApproximationSeconds(seconds)` |  | ✅ | ✅ |  |
| `SetCanRoundUpIntervals(canRound)` |  | ✅ | ✅ |  |
| `SetCanRoundUpLastUnit(canRound)` |  | ✅ | ✅ |  |
| `SetConvertToLower(convert)` |  | ✅ | ✅ |  |
| `SetDefaultAbbreviation(abbreviation)` |  | ✅ | ✅ |  |
| `SetDesiredUnitCount(count)` |  | ✅ | ✅ |  |
| `SetDesiredUnitCountCurve(curve)` |  | ✅ | ✅ |  |
| `SetMaxInterval(interval)` |  | ✅ | ✅ |  |
| `SetMaxIntervalCurve(curve)` |  | ✅ | ✅ |  |
| `SetMillisecondsThreshold(threshold)` |  | ✅ | ✅ |  |
| `SetMinInterval(interval)` |  | ✅ | ✅ |  |
| `SetMinIntervalCurve(curve)` |  | ✅ | ✅ |  |
| `SetRounding(rounding)` |  | ✅ | ✅ |  |
| `SetStripIntervalWhitespace(strip)` |  | ✅ | ✅ |  |

### Signatures

#### CanApproximate
> Returns true if the given number of seconds is within an appropriate range for approximated formatting.
```lua
CanApproximate(seconds: Seconds) -> canApproximate: bool
```
Flags: secret args only when untainted

#### CanRoundUpIntervals
> Returns true if the formatter can promote values to higher interval bands.
```lua
CanRoundUpIntervals() -> canRound: bool
```

#### CanRoundUpLastUnit
> Returns true if the formatter should round the final unit up rather than down.
```lua
CanRoundUpLastUnit() -> canRound: bool
```

#### EvaluateDesiredUnitCount
> Returns the unit count that a given number of seconds will use for formatting.
```lua
EvaluateDesiredUnitCount(seconds: Seconds) -> count: number
```
Flags: secret args only when untainted

#### EvaluateMaxInterval
> Returns the maximum interval band that a given number of seconds will use for formatting.
```lua
EvaluateMaxInterval(seconds: Seconds) -> interval: SecondsFormatterInterval
```
Flags: secret args only when untainted

#### EvaluateMinInterval
> Returns the minimum interval band that a given number of seconds will use for formatting.
```lua
EvaluateMinInterval(seconds: Seconds) -> interval: SecondsFormatterInterval
```
Flags: secret args only when untainted

#### Format
> Formats a number of seconds and returns the resulting string.
```lua
Format(seconds: Seconds, abbreviation: SecondsFormatterAbbreviation?) -> formattedSeconds: string
```
Flags: secret args only when untainted

#### FormatZero
> Returns formatted string representing a zero second duration.
```lua
FormatZero(abbreviation: SecondsFormatterAbbreviation?) -> formattedSeconds: string
```
Flags: secret args only when untainted

#### GetApproximationSeconds
> Returns the threshold below which numeric values are formatted as approximated strings.
```lua
GetApproximationSeconds() -> approximationSeconds: Seconds
```

#### GetConvertToLower
> Returns true if the formatter should lowercase all unit format strings.
```lua
GetConvertToLower() -> convert: bool
```

#### GetDefaultAbbreviation
> Returns the default abbreviation mode used for formatting.
```lua
GetDefaultAbbreviation() -> abbreviation: SecondsFormatterAbbreviation?
```

#### GetDesiredUnitCount
> Returns the desired unit count for formatting.
```lua
GetDesiredUnitCount() -> count: number?
```

#### GetDesiredUnitCountCurve
> Returns the desired unit count curve for formatting.
```lua
GetDesiredUnitCountCurve() -> curve: LuaCurveObject?
```

#### GetMaxInterval
> Returns the maximum interval band permitted for formatting.
```lua
GetMaxInterval() -> interval: SecondsFormatterInterval?
```

#### GetMaxIntervalCurve
> Returns the maximum interval band curve permitted for formatting.
```lua
GetMaxIntervalCurve() -> curve: LuaCurveObject?
```

#### GetMillisecondsThreshold
> Returns the threshold below which a value will be formatted as a decimal number of seconds with one place for milliseconds (eg. '3.4')
```lua
GetMillisecondsThreshold() -> threshold: Seconds
```

#### GetMinInterval
> Returns the minimum interval band permitted for formatting.
```lua
GetMinInterval() -> interval: SecondsFormatterInterval?
```

#### GetMinIntervalCurve
> Returns the minimum interval band curve permitted for formatting.
```lua
GetMinIntervalCurve() -> curve: LuaCurveObject?
```

#### GetRounding
> Returns how fractional seconds are rounded when not displaying milliseconds.
```lua
GetRounding() -> rounding: SecondsFormatterRounding
```

#### GetStripIntervalWhitespace
> Returns the whitespace stripping mode of the formatter.
```lua
GetStripIntervalWhitespace() -> strip: SecondsFormatterIntervalWhitespace
```

#### Reset
> Resets all stored configuration of the formatter.
```lua
Reset()
```

#### SetApproximationSeconds
> Configures the formatter to render numeric values between zero and this value as approximated strings (eg. '< 1m').
```lua
SetApproximationSeconds(seconds: Seconds)
```
Flags: secret args only when untainted

#### SetCanRoundUpIntervals
> Configures the formatter to promote intervals if values are large enough (eg. '60m' -> '1h').
```lua
SetCanRoundUpIntervals(canRound: bool)
```
Flags: secret args only when untainted

#### SetCanRoundUpLastUnit
> Configures the formatter to round the last formatted unit up, rather than down.
```lua
SetCanRoundUpLastUnit(canRound: bool)
```
Flags: secret args only when untainted

#### SetConvertToLower
> Configures the formatter to convert all interval format strings to lowercase.
```lua
SetConvertToLower(convert: bool)
```
Flags: secret args only when untainted

#### SetDefaultAbbreviation
> Sets the default abbreviation mode used for formatting.
```lua
SetDefaultAbbreviation(abbreviation: SecondsFormatterAbbreviation)
```
Flags: secret args only when untainted

#### SetDesiredUnitCount
> Sets the desired unit count used for formatting.
```lua
SetDesiredUnitCount(count: number)
```
Flags: secret args only when untainted

#### SetDesiredUnitCountCurve
> Sets the desired unit count used for formatting to a curve that will be evaluated with seconds values to produce a desired unit count.
```lua
SetDesiredUnitCountCurve(curve: LuaCurveObject)
```
Flags: secret args only when untainted

#### SetMaxInterval
> Sets the maximum interval band used for formatting.
```lua
SetMaxInterval(interval: SecondsFormatterInterval)
```
Flags: secret args only when untainted

#### SetMaxIntervalCurve
> Sets the maximum interval band used for formatting to a curve that will be evaluated with seconds values to produce a value matching a SecondsFormatterInterval enum member.
```lua
SetMaxIntervalCurve(curve: LuaCurveObject)
```
Flags: secret args only when untainted

#### SetMillisecondsThreshold
> Sets the threshold below which a value will be formatted as a decimal number of seconds with one place for milliseconds (eg. '3.4')
```lua
SetMillisecondsThreshold(threshold: Seconds)
```
Flags: secret args only when untainted

#### SetMinInterval
> Sets the minimum interval band used for formatting.
```lua
SetMinInterval(interval: SecondsFormatterInterval)
```
Flags: secret args only when untainted

#### SetMinIntervalCurve
> Sets the minimum interval band used for formatting to a curve that will be evaluated with seconds values to produce a value matching a SecondsFormatterInterval enum member.
```lua
SetMinIntervalCurve(curve: LuaCurveObject)
```
Flags: secret args only when untainted

#### SetRounding
> Sets how fractional seconds are rounded when not displaying milliseconds.
```lua
SetRounding(rounding: SecondsFormatterRounding)
```
Flags: secret args only when untainted

#### SetStripIntervalWhitespace
> Sets the whitespace stripping mode for the formatter.
```lua
SetStripIntervalWhitespace(strip: SecondsFormatterIntervalWhitespace)
```
Flags: secret args only when untainted

