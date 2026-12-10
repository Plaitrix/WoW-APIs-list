# TimedSignalMapAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `CancelAllSignals()` |  | ✅ | ✅ |  |
| `CancelSignal(key)` |  | ✅ | ✅ |  |
| `GetNextSignal()` | key, time | ✅ | ✅ |  |
| `GetSignalCount()` | count | ✅ | ✅ |  |
| `GetSignalTime(key)` | time | ✅ | ✅ |  |
| `HasSignal(key)` | hasSignal | ✅ | ✅ |  |
| `SignalAfter(key, secondsFromNow)` |  | ✅ | ✅ |  |
| `SignalAt(key, time)` |  | ✅ | ✅ |  |

### Signatures

#### CancelAllSignals
> Cancels all scheduled signals.
```lua
CancelAllSignals()
```

#### CancelSignal
> Cancels the scheduled signal for the specified key, if one exists.
```lua
CancelSignal(key: number)
```
Flags: secret args only when untainted

#### GetNextSignal
> Returns the next key due to signal along with its scheduled time.
```lua
GetNextSignal() -> key: number, time: FrameTime
```

#### GetSignalCount
> Returns the number of keys currently scheduled to signal.
```lua
GetSignalCount() -> count: size
```

#### GetSignalTime
> Returns the absolute time at which the specified key is scheduled to signal.
```lua
GetSignalTime(key: number) -> time: FrameTime?
```
Flags: secret args only when untainted

#### HasSignal
> Returns whether the specified key is currently scheduled to signal.
```lua
HasSignal(key: number) -> hasSignal: bool
```
Flags: secret args only when untainted

#### SignalAfter
> Schedules the specified key to signal after a delay from the current time, replacing any existing schedule for that key.
```lua
SignalAfter(key: number, secondsFromNow: Seconds)
```
Flags: secret args only when untainted

#### SignalAt
> Schedules the specified key to signal at an absolute time, replacing any existing schedule for that key.
```lua
SignalAt(key: number, time: FrameTime)
```
Flags: secret args only when untainted

