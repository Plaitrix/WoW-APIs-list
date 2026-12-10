# DurationUtil (`C_DurationUtil`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_DurationUtil.CreateDuration()` | duration |  |
| `C_DurationUtil.CreateDurationTextBinding()` | binding |  |
| `C_DurationUtil.CreateManualClock()` | clock |  |

### Signatures

#### C_DurationUtil.CreateDuration
> Creates a zero duration container that can represent a time span.
```lua
C_DurationUtil.CreateDuration() -> duration: LuaDurationObject
```

#### C_DurationUtil.CreateDurationTextBinding
> Creates a duration text binding, which automatically updates a font string with formatted text derived from a duration object.
```lua
C_DurationUtil.CreateDurationTextBinding() -> binding: DurationTextBinding
```

#### C_DurationUtil.CreateManualClock
> Creates a manually driven time source for use with duration objects.
```lua
C_DurationUtil.CreateManualClock() -> clock: LuaDurationManualClock
```

