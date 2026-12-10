# AddOnProfiler (`C_AddOnProfiler`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_AddOnProfiler.AddMeasuredCallEvent(name)` |  | ✅ | ✅ |  |
| `C_AddOnProfiler.AddPerformanceMessageShown(msg)` |  | ✅ | ✅ | restricted |
| `C_AddOnProfiler.CheckForPerformanceMessage()` | msg | ✅ | ✅ |  |
| `C_AddOnProfiler.GetAddOnMetric(name, metric)` | result | ✅ | ✅ |  |
| `C_AddOnProfiler.GetApplicationMetric(metric)` | result | ✅ | ✅ |  |
| `C_AddOnProfiler.GetOverallMetric(metric)` | result | ✅ | ✅ |  |
| `C_AddOnProfiler.GetTicksPerSecond()` | frequency | ✅ | ✅ |  |
| `C_AddOnProfiler.GetTopKAddOnsForMetric(metric, k)` | results | ✅ | ✅ |  |
| `C_AddOnProfiler.IsEnabled()` | enabled | ✅ | ✅ |  |
| `C_AddOnProfiler.MeasureCall(func, arguments)` | results, returns | ✅ | ✅ |  |

### Signatures

#### C_AddOnProfiler.AddMeasuredCallEvent
> Adds a measured event to any ongoing measured calls. If no such calls are currently taking place, this function does nothing.
```lua
C_AddOnProfiler.AddMeasuredCallEvent(name: stringView)
```
Flags: secret args only when untainted

#### C_AddOnProfiler.AddPerformanceMessageShown
> Internal API for telemetry.
```lua
C_AddOnProfiler.AddPerformanceMessageShown(msg: AddOnPerformanceMessage)
```
Flags: restricted, secret args only when untainted

#### C_AddOnProfiler.CheckForPerformanceMessage
> Optimized check for determining if AddOns are severely impacting UI performance.
```lua
C_AddOnProfiler.CheckForPerformanceMessage() -> msg: AddOnPerformanceMessage
```

#### C_AddOnProfiler.GetAddOnMetric
> Gets an AddOn profiler value - all times returned are in milliseconds.
```lua
C_AddOnProfiler.GetAddOnMetric(name: cstring, metric: AddOnProfilerMetric) -> result: number
```
Flags: secret args only when untainted

#### C_AddOnProfiler.GetApplicationMetric
> Overall profiling data for the entire application (not just the UI)
```lua
C_AddOnProfiler.GetApplicationMetric(metric: AddOnProfilerMetric) -> result: number
```
Flags: secret args only when untainted

#### C_AddOnProfiler.GetOverallMetric
> Overall profiling data for all addons
```lua
C_AddOnProfiler.GetOverallMetric(metric: AddOnProfilerMetric) -> result: number
```
Flags: secret args only when untainted

#### C_AddOnProfiler.GetTicksPerSecond
> Returns the number of profiling clock ticks that occur within a single real-time second.
```lua
C_AddOnProfiler.GetTicksPerSecond() -> frequency: BigInteger
```

#### C_AddOnProfiler.GetTopKAddOnsForMetric
> Gets top K AddOns for a given metric.
```lua
C_AddOnProfiler.GetTopKAddOnsForMetric(metric: AddOnProfilerMetric, k: number) -> results: AddOnProfilerResult[]
```
Flags: secret args only when untainted

#### C_AddOnProfiler.IsEnabled
> AddOn profiler will be enabled for all users, but this will return false if it ever isn't
```lua
C_AddOnProfiler.IsEnabled() -> enabled: bool
```

#### C_AddOnProfiler.MeasureCall
> Performs a profiled measurement of a single function call with any supplied arguments.
```lua
C_AddOnProfiler.MeasureCall(func: LuaValueVariant, arguments: LuaValueVariant) -> results: AddOnProfilerCallResults, returns: LuaValueVariant
```
Flags: secret args only when untainted

## Tables (enums and structures)

### AddOnPerformanceMessage (Structure)
| Field | Type | Notes |
|---|---|---|
| `type` | AddOnPerformanceMessageType |  |
| `metric` | AddOnProfilerMetric |  |
| `addOnName` | string? |  |
| `metricValue` | number |  |
| `thresholdValue` | number |  |

### AddOnProfilerCallEvent (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string | User-defined string describing the measured event. |
| `allocatedBytes` | BigUInteger | Snapshot of the allocated byte count when this event was recorded. |
| `deallocatedBytes` | BigUInteger | Snapshot of the deallocated byte count when this event was recorded. |
| `elapsedMilliseconds` | number | Snapshot of the elapsed milliseconds when this event was recorded. |
| `elapsedTicks` | BigInteger | Snapshot of the elapsed tick count when this event was recorded. |

### AddOnProfilerCallResults (Structure)
| Field | Type | Notes |
|---|---|---|
| `elapsedMilliseconds` | number | Total number of milliseconds spent executing the function. |
| `elapsedTicks` | BigInteger | Total number of profiling clock ticks spent executing the function. |
| `allocatedBytes` | BigUInteger | Total number of bytes allocated during call execution. |
| `deallocatedBytes` | BigUInteger | Total number of bytes deallocated during call execution. |
| `events` | AddOnProfilerCallEvent[] | Events recorded by any AddMeasuredCallEvent calls that took place during function execution. |

### AddOnProfilerResult (Structure)
| Field | Type | Notes |
|---|---|---|
| `addOnName` | cstring |  |
| `metricValue` | number |  |

