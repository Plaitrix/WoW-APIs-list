# PerformanceScript (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `GetAddOnCPUUsage(name)` | result |  |
| `GetAddOnMemoryUsage(name)` | result |  |
| `GetEventCPUUsage()` | call_time, call_count |  |
| `GetFrameCPUUsage(frame, includeChildren)` | call_time, call_count |  |
| `GetFunctionCPUUsage()` | call_time, call_count |  |
| `GetScriptCPUUsage()` | result |  |
| `ResetCPUUsage()` |  |  |
| `UpdateAddOnCPUUsage()` |  |  |
| `UpdateAddOnMemoryUsage()` |  |  |

### Signatures

#### GetAddOnCPUUsage
```lua
GetAddOnCPUUsage(name: uiAddon) -> result: number
```
Flags: secret args only when untainted

#### GetAddOnMemoryUsage
```lua
GetAddOnMemoryUsage(name: uiAddon) -> result: number
```
Flags: secret args only when untainted

#### GetEventCPUUsage
```lua
GetEventCPUUsage() -> call_time: number, call_count: number
```

#### GetFrameCPUUsage
```lua
GetFrameCPUUsage(frame: SimpleFrame, includeChildren: bool) -> call_time: number, call_count: number
```
Flags: secret args only when untainted

#### GetFunctionCPUUsage
```lua
GetFunctionCPUUsage() -> call_time: number, call_count: number
```

#### GetScriptCPUUsage
```lua
GetScriptCPUUsage() -> result: number
```

#### ResetCPUUsage
```lua
ResetCPUUsage()
```

#### UpdateAddOnCPUUsage
```lua
UpdateAddOnCPUUsage()
```

#### UpdateAddOnMemoryUsage
```lua
UpdateAddOnMemoryUsage()
```

