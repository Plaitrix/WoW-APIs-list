# PerformanceScript (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetAddOnCPUUsage(name)` | result | ✅ | ✅ |  |
| `GetAddOnMemoryUsage(name)` | result | ✅ | ✅ |  |
| `GetEventCPUUsage()` | call_time, call_count | ✅ | ✅ |  |
| `GetFrameCPUUsage(frame, includeChildren)` | call_time, call_count | ✅ | ✅ |  |
| `GetFunctionCPUUsage()` | call_time, call_count | ✅ | ✅ |  |
| `GetScriptCPUUsage()` | result | ✅ | ✅ |  |
| `ResetCPUUsage()` |  | ✅ | ✅ |  |
| `UpdateAddOnCPUUsage()` |  | ✅ | ✅ |  |
| `UpdateAddOnMemoryUsage()` |  | ✅ | ✅ |  |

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

