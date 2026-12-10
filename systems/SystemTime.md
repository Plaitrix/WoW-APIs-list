# SystemTime (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetGameTime()` | hour, minute | ✅ | ✅ |  |
| `GetLocalGameTime()` | hour, minute | ✅ | ✅ |  |
| `GetServerTime()` | time | ✅ | ✅ |  |
| `GetSessionTime()` | time | ✅ | ✅ |  |
| `GetTickTime()` | time | ✅ | ✅ |  |
| `GetTime()` | time | ✅ | ✅ |  |
| `IsUsingFixedTimeStep()` | isUsingFixedTimeStep | ✅ | ✅ |  |

### Signatures

#### GetGameTime
```lua
GetGameTime() -> hour: number, minute: number
```

#### GetLocalGameTime
```lua
GetLocalGameTime() -> hour: number, minute: number
```

#### GetServerTime
```lua
GetServerTime() -> time: number
```

#### GetSessionTime
```lua
GetSessionTime() -> time: number
```

#### GetTickTime
```lua
GetTickTime() -> time: number
```

#### GetTime
```lua
GetTime() -> time: number
```

#### IsUsingFixedTimeStep
```lua
IsUsingFixedTimeStep() -> isUsingFixedTimeStep: bool
```

