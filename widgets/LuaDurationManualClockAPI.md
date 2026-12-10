# LuaDurationManualClockAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `AdvanceTime(delta)` |  | ✅ | ✅ |  |
| `ResetTime()` |  | ✅ | ✅ |  |
| `RewindTime(delta)` |  | ✅ | ✅ |  |
| `SetTime(time)` |  | ✅ | ✅ |  |

### Signatures

#### AdvanceTime
> Advances the clock by a specified number of seconds.
```lua
AdvanceTime(delta: Seconds)
```
Flags: secret args only when untainted

#### ResetTime
> Resets the clock to a zero time value.
```lua
ResetTime()
```

#### RewindTime
> Rewinds the clock by a specified number of seconds.
```lua
RewindTime(delta: Seconds)
```
Flags: secret args only when untainted

#### SetTime
> Sets the current clock timestamp to a given value.
```lua
SetTime(time: FrameTime)
```
Flags: secret args only when untainted

