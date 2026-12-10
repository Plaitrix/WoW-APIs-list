# UITimer (`C_Timer`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_Timer.After(seconds, callback)` |  |  |
| `C_Timer.NewTicker(seconds, callback, [iterations])` | cbObject |  |
| `C_Timer.NewTimedSignalMap(callback)` | signalMap |  |
| `C_Timer.NewTimer(seconds, callback)` | cbObject |  |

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

