# SystemTime (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `GetGameTime()` | hour, minute |  |
| `GetLocalGameTime()` | hour, minute |  |
| `GetServerTime()` | time |  |
| `GetSessionTime()` | time |  |
| `GetTickTime()` | time |  |
| `GetTime()` | time |  |
| `IsUsingFixedTimeStep()` | isUsingFixedTimeStep |  |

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

