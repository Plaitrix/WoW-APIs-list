# LuaDurationObjectAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `Assign(other)` |  | ✅ | ✅ |  |
| `Copy()` | copy | ✅ | ✅ | never secret |
| `EvaluateElapsedDuration(curve, modifier)` | result | ✅ | ✅ |  |
| `EvaluateElapsedPercent(curve, modifier)` | result | ✅ | ✅ |  |
| `EvaluateRemainingDuration(curve, modifier)` | result | ✅ | ✅ |  |
| `EvaluateRemainingPercent(curve, modifier)` | result | ✅ | ✅ |  |
| `EvaluateTotalDuration(curve, modifier)` | result | ✅ | ✅ |  |
| `FormatElapsedDuration(formatter, modifier)` | formatted | ✅ | ✅ |  |
| `FormatRemainingDuration(formatter, modifier)` | formatted | ✅ | ✅ |  |
| `FormatTotalDuration(formatter, modifier)` | formatted | ✅ | ✅ |  |
| `GetClock()` | clock | ✅ | ✅ |  |
| `GetClockTime()` | clockTime | ✅ | ✅ |  |
| `GetElapsedDuration(modifier)` | elapsedDuration | ✅ | ✅ |  |
| `GetElapsedPercent(modifier)` | elapsedPercent | ✅ | ✅ |  |
| `GetEndTime(modifier)` | endTime | ✅ | ✅ |  |
| `GetModRate()` | modRate | ✅ | ✅ |  |
| `GetRemainingDuration(modifier)` | remainingDuration | ✅ | ✅ |  |
| `GetRemainingPercent(modifier)` | remainingPercent | ✅ | ✅ |  |
| `GetStartTime(modifier)` | startTime | ✅ | ✅ |  |
| `GetTotalDuration(modifier)` | totalDuration | ✅ | ✅ |  |
| `HasExpired(modifier)` | hasExpired | ✅ | ✅ |  |
| `HasSecretValues()` | hasSecretValues | ✅ | ✅ | never secret |
| `HasStarted(modifier)` | hasStarted | ✅ | ✅ |  |
| `IsActive(modifier)` | isActive | ✅ | ✅ |  |
| `IsZero()` | isZero | ✅ | ✅ |  |
| `Reset()` |  | ✅ | ✅ |  |
| `SetClock([clock])` |  | ✅ | ✅ |  |
| `SetTimeFromEnd(endTime, duration, modRate)` |  | ✅ | ✅ |  |
| `SetTimeFromStart(startTime, duration, modRate)` |  | ✅ | ✅ |  |
| `SetTimeSpan(startTime, endTime)` |  | ✅ | ✅ |  |
| `SetToDefaults()` |  | ✅ | ✅ |  |

### Signatures

#### Assign
> Copies another duration object and assigns it to this one.
```lua
Assign(other: LuaDurationObject)
```
Flags: secret args only when untainted

#### Copy
> Returns a copy of this duration object.
```lua
Copy() -> copy: LuaDurationObject
```
Flags: never secret

#### EvaluateElapsedDuration
> Calculates the elapsed duration in seconds and evaluates it against a supplied curve.
```lua
EvaluateElapsedDuration(curve: LuaCurveObjectBase, modifier: DurationTimeModifier) -> result: LuaCurveEvaluatedResult
```
Flags: secret args only when untainted

#### EvaluateElapsedPercent
> Calculates the elapsed duration as a percentage value and evaluates it against a supplied curve.
```lua
EvaluateElapsedPercent(curve: LuaCurveObjectBase, modifier: DurationTimeModifier) -> result: LuaCurveEvaluatedResult
```
Flags: secret args only when untainted

#### EvaluateRemainingDuration
> Calculates the remaining duration in seconds and evaluates it against a supplied curve.
```lua
EvaluateRemainingDuration(curve: LuaCurveObjectBase, modifier: DurationTimeModifier) -> result: LuaCurveEvaluatedResult
```
Flags: secret args only when untainted

#### EvaluateRemainingPercent
> Calculates the remaining duration as a percentage value and evaluates it against a supplied curve.
```lua
EvaluateRemainingPercent(curve: LuaCurveObjectBase, modifier: DurationTimeModifier) -> result: LuaCurveEvaluatedResult
```
Flags: secret args only when untainted

#### EvaluateTotalDuration
> Calculates the total duration in seconds and evaluates it against a supplied curve.
```lua
EvaluateTotalDuration(curve: LuaCurveObjectBase, modifier: DurationTimeModifier) -> result: LuaCurveEvaluatedResult
```
Flags: secret args only when untainted

#### FormatElapsedDuration
> Formats the elapsed duration of this object to a string.
```lua
FormatElapsedDuration(formatter: NumericFormatter, modifier: DurationTimeModifier) -> formatted: string
```
Flags: secret args only when untainted

#### FormatRemainingDuration
> Formats the remaining duration of this object to a string.
```lua
FormatRemainingDuration(formatter: NumericFormatter, modifier: DurationTimeModifier) -> formatted: string
```
Flags: secret args only when untainted

#### FormatTotalDuration
> Formats the total duration of this object to a string.
```lua
FormatTotalDuration(formatter: NumericFormatter, modifier: DurationTimeModifier) -> formatted: string
```
Flags: secret args only when untainted

#### GetClock
> Returns the clock source used by this object.
```lua
GetClock() -> clock: LuaDurationClock?
```

#### GetClockTime
> Returns the current time of the clock source used by this object.
```lua
GetClockTime() -> clockTime: FrameTime
```

#### GetElapsedDuration
> Calculates the elapsed duration of the stored time span.
```lua
GetElapsedDuration(modifier: DurationTimeModifier) -> elapsedDuration: Seconds
```
Flags: secret args only when untainted

#### GetElapsedPercent
> Calculates the elapsed duration as a percentage value.
```lua
GetElapsedPercent(modifier: DurationTimeModifier) -> elapsedPercent: number
```
Flags: secret args only when untainted

#### GetEndTime
> Calculates the end time of the stored time span.
```lua
GetEndTime(modifier: DurationTimeModifier) -> endTime: FrameTime
```
Flags: secret args only when untainted

#### GetModRate
> Returns the divisor used to convert a duration from real time to base time.
```lua
GetModRate() -> modRate: number
```

#### GetRemainingDuration
> Calculates the remaining duration of the stored time span.
```lua
GetRemainingDuration(modifier: DurationTimeModifier) -> remainingDuration: Seconds
```
Flags: secret args only when untainted

#### GetRemainingPercent
> Calculates the remaining duration as a percentage value.
```lua
GetRemainingPercent(modifier: DurationTimeModifier) -> remainingPercent: number
```
Flags: secret args only when untainted

#### GetStartTime
> Calculates the start time of the stored time span.
```lua
GetStartTime(modifier: DurationTimeModifier) -> startTime: FrameTime
```
Flags: secret args only when untainted

#### GetTotalDuration
> Calculates the total duration of the stored time span.
```lua
GetTotalDuration(modifier: DurationTimeModifier) -> totalDuration: Seconds
```
Flags: secret args only when untainted

#### HasExpired
> Returns true once the duration has reached its end time.
```lua
HasExpired(modifier: DurationTimeModifier) -> hasExpired: bool
```
Flags: secret args only when untainted

#### HasSecretValues
> Returns true if the duration has been configured with any secret values.
```lua
HasSecretValues() -> hasSecretValues: bool
```
Flags: never secret

#### HasStarted
> Returns true once the duration has reached its start time.
```lua
HasStarted(modifier: DurationTimeModifier) -> hasStarted: bool
```
Flags: secret args only when untainted

#### IsActive
> Returns true while the duration is at or after its start time and before its end time.
```lua
IsActive(modifier: DurationTimeModifier) -> isActive: bool
```
Flags: secret args only when untainted

#### IsZero
> Returns true if the duration object is measuring a zero duration time span.
```lua
IsZero() -> isZero: bool
```

#### Reset
> Resets the duration object to represent a zero duration time span.
```lua
Reset()
```

#### SetClock
> Configures the clock source used by this object.
```lua
SetClock(clock: LuaDurationClock?)
```
Flags: secret args only when untainted

#### SetTimeFromEnd
> Configures the duration object to represent an end time and a duration.
```lua
SetTimeFromEnd(endTime: FrameTime, duration: Seconds, modRate: number)
```
Flags: secret args only when untainted

#### SetTimeFromStart
> Configures the duration object to represent a start time and a duration.
```lua
SetTimeFromStart(startTime: FrameTime, duration: Seconds, modRate: number)
```
Flags: secret args only when untainted

#### SetTimeSpan
> Configures the duration object to represent a fixed start and end time span. If the end time is earlier than the start time, the duration will clamp to zero.
```lua
SetTimeSpan(startTime: FrameTime, endTime: FrameTime)
```
Flags: secret args only when untainted

#### SetToDefaults
> Resets all state on the duration, and clears the secret values flag.
```lua
SetToDefaults()
```

