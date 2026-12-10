# UITimer (`C_Timer`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Timer.After(seconds, callback)` |  | ✅ | ✅ |  |
| `C_Timer.NewTicker(seconds, callback, [iterations])` | cbObject | ✅ | ✅ |  |
| `C_Timer.NewTimedSignalMap(callback)` | signalMap | ✅ | ✅ |  |
| `C_Timer.NewTimer(seconds, callback)` | cbObject | ✅ | ✅ |  |

### Signatures

#### C_Timer.After
```lua
C_Timer.After(seconds: number, callback: TimerCallback)
```
Flags: secret args only when untainted

#### C_Timer.NewTicker
```lua
C_Timer.NewTicker(seconds: number, callback: TickerCallback, iterations: number?) -> cbObject: TickerCallback
```
Flags: secret args only when untainted

#### C_Timer.NewTimedSignalMap
> Creates a new timed signal map that invokes the supplied callback with each key as it becomes due.
```lua
C_Timer.NewTimedSignalMap(callback: TimedSignalMapCallback) -> signalMap: TimedSignalMap
```
Flags: secret args only when untainted

#### C_Timer.NewTimer
```lua
C_Timer.NewTimer(seconds: number, callback: TickerCallback) -> cbObject: TickerCallback
```
Flags: secret args only when untainted

## Tables (enums and structures)

### TickerCallback (CallbackType)

### TimerCallback (CallbackType)

