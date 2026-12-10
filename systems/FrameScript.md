# FrameScript (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `AddSourceLocationExclude(fileName)` |  | ✅ | ✅ |  |
| `CreateFrameWithOptions(options)` | frame | ✅ | ✅ |  |
| `CreateFromMixins(mixins)` | object | ✅ | ✅ |  |
| `CreateSecureDelegate(luaFunction, [options])` | secureDelegateFunction | ✅ | ✅ | restricted |
| `CreateWindow(popupStyle, topMost)` | window | ✅ | ✅ |  |
| `GetCallstackHeight()` | height | ✅ | ✅ |  |
| `GetCurrentEventID()` | eventID | ✅ | ✅ |  |
| `GetErrorCallstackHeight()` | height | ✅ | ✅ |  |
| `GetEventTime(eventProfileIndex)` | totalElapsedTime, numExecutedHandlers, slowestHandlerName, slowestHandlerTime | ✅ | ✅ |  |
| `GetForbiddenObjectTable(object)` | forbiddenTable | ✅ | ✅ |  |
| `GetScriptBucketThrottleLimits()` | limits | ✅ | ✅ |  |
| `GetSourceLocation()` | location | ✅ | ✅ |  |
| `Mixin(object, mixins)` | outObject | ✅ | ✅ |  |
| `RegisterEventCallback(eventName, callback)` |  | ✅ | ✅ |  |
| `RegisterUnitEventCallback(eventName, callback, unit)` |  | ✅ | ✅ |  |
| `RunScript(text)` |  | ✅ | ✅ |  |
| `SetErrorCallstackHeight([height])` |  | ✅ | ✅ |  |
| `UnregisterEventCallback(eventName, callback)` |  | ✅ | ✅ |  |
| `UnregisterUnitEventCallback(eventName, callback, unit)` |  | ✅ | ✅ |  |
| `canaccessallvalues(values)` | canAccessAllValues | ✅ | ✅ |  |
| `canaccesssecrets()` | canAccessSecrets | ✅ | ✅ |  |
| `canaccesstable(table)` | canAccessTable | ✅ | ✅ |  |
| `canaccessvalue(value)` | canAccessValue | ✅ | ✅ |  |
| `debugprofilestart()` |  | ✅ | ✅ |  |
| `debugprofilestop()` | elapsedMilliseconds | ✅ | ✅ |  |
| `dropsecretaccess()` |  | ✅ | ✅ |  |
| `dumpobject([value])` | result | ✅ | ✅ |  |
| `hasanysecretvalues(values)` | isAnyValueSecret | ✅ | ✅ |  |
| `issecrettable(table)` | isSecretOrContentsSecret | ✅ | ✅ |  |
| `issecretvalue(value)` | isSecret | ✅ | ✅ |  |
| `mapvalues(func, values)` | mapped | ✅ | ✅ |  |
| `scrub(values)` | scrubbed | ✅ | ✅ |  |
| `scrubsecretvalues(values)` | scrubbed | ✅ | ✅ |  |
| `secretunwrap(values)` | unwrapped | ✅ | ✅ | restricted |
| `secretwrap(values)` | wrapped | ✅ | ✅ |  |
| `securecallmethod(object, method, arguments)` | results | ✅ | ✅ |  |
| `securecopy([value], [options])` | copy | ✅ | ✅ |  |
| `settablesecurity(table, option)` |  | ✅ | ✅ | restricted |

### Signatures

#### AddSourceLocationExclude
```lua
AddSourceLocationExclude(fileName: cstring)
```
Flags: secret args only when untainted

#### CreateFrameWithOptions
```lua
CreateFrameWithOptions(options: CreateFrameOptions) -> frame: SimpleFrame
```
Flags: secret args only when untainted

#### CreateFromMixins
```lua
CreateFromMixins(mixins: LuaValueVariant) -> object: LuaValueVariant
```
Flags: secret args only when untainted

#### CreateSecureDelegate
> Creates a secure delegate closure for a Lua function. The delegate invokes the original function in a protected call context with secure execution taint, and supports passing and returning values directly.
```lua
CreateSecureDelegate(luaFunction: LuaValueReference, options: SecureDelegateOptions?) -> secureDelegateFunction: LuaValueReference
```
Flags: restricted, secret args only when untainted

#### CreateWindow
```lua
CreateWindow(popupStyle: bool, topMost: bool) -> window: SimpleWindow?
```
Flags: secret args only when untainted

#### GetCallstackHeight
```lua
GetCallstackHeight() -> height: number
```

#### GetCurrentEventID
```lua
GetCurrentEventID() -> eventID: number?
```

#### GetErrorCallstackHeight
```lua
GetErrorCallstackHeight() -> height: number?
```

#### GetEventTime
```lua
GetEventTime(eventProfileIndex: number) -> totalElapsedTime: number, numExecutedHandlers: number, slowestHandlerName: cstring, slowestHandlerTime: number
```
Flags: secret args only when untainted

#### GetForbiddenObjectTable
```lua
GetForbiddenObjectTable(object: FrameScriptObject) -> forbiddenTable: FrameScriptObject
```
Flags: secret args only when untainted

#### GetScriptBucketThrottleLimits
```lua
GetScriptBucketThrottleLimits() -> limits: ScriptBucketThrottleLimits
```

#### GetSourceLocation
```lua
GetSourceLocation() -> location: string
```

#### Mixin
```lua
Mixin(object: LuaValueVariant, mixins: LuaValueVariant) -> outObject: LuaValueVariant
```
Flags: secret args only when untainted

#### RegisterEventCallback
```lua
RegisterEventCallback(eventName: cstring, callback: EventCallbackType)
```
Flags: secret args only when untainted

#### RegisterUnitEventCallback
```lua
RegisterUnitEventCallback(eventName: cstring, callback: EventCallbackType, unit: UnitToken)
```
Flags: secret args only when untainted

#### RunScript
```lua
RunScript(text: cstring)
```
Flags: secret args only when untainted

#### SetErrorCallstackHeight
```lua
SetErrorCallstackHeight(height: number?)
```
Flags: secret args only when untainted

#### UnregisterEventCallback
```lua
UnregisterEventCallback(eventName: cstring, callback: EventCallbackType)
```
Flags: secret args only when untainted

#### UnregisterUnitEventCallback
```lua
UnregisterUnitEventCallback(eventName: cstring, callback: EventCallbackType, unit: UnitToken)
```
Flags: secret args only when untainted

#### canaccessallvalues
> Returns true if the immediate calling function has appropriate permissions to access and operate on all supplied values.
```lua
canaccessallvalues(values: LuaValueReference) -> canAccessAllValues: bool
```
Flags: secret args only when untainted

#### canaccesssecrets
> Returns true if the immediate calling function has appropriate permissions to access or operate on secret values.
```lua
canaccesssecrets() -> canAccessSecrets: bool
```

#### canaccesstable
> Returns true if the immediate calling function has appropriate permissions to index secret tables. This will return false if the caller cannot access the table value itself, or if access to the table contents is disallowed by taint.
```lua
canaccesstable(table: LuaValueReference) -> canAccessTable: bool
```
Flags: secret args only when untainted

#### canaccessvalue
> Returns true if the immediate calling function has appropriate permissions to access and operate on a specific value.
```lua
canaccessvalue(value: LuaValueReference) -> canAccessValue: bool
```
Flags: secret args only when untainted

#### debugprofilestart
> Starts a timer for profiling. The final time can be obtained by calling debugprofilestop.
```lua
debugprofilestart()
```

#### debugprofilestop
> Returns the time in milliseconds since the last debugprofilestart call.
```lua
debugprofilestop() -> elapsedMilliseconds: number
```

#### dropsecretaccess
> Removes the ability for the immediate calling function to access secret values.
```lua
dropsecretaccess()
```

#### dumpobject
> Invokes the '__dump' metamethod on any value (if present), returning its result.
```lua
dumpobject(value: LuaValueReference?) -> result: LuaValueReference?
```
Flags: secret args only when untainted

#### hasanysecretvalues
> Returns true if a supplied value is a secret value.
```lua
hasanysecretvalues(values: LuaValueReference) -> isAnyValueSecret: bool
```
Flags: secret args only when untainted

#### issecrettable
> Returns true if a supplied value is a secret table. This function will return true if the table value itself is secret, or if flags on the table are set such that accesses of the table would produce secrets.
```lua
issecrettable(table: LuaValueReference) -> isSecretOrContentsSecret: bool
```
Flags: secret args only when untainted

#### issecretvalue
> Returns true if a supplied value is a secret value.
```lua
issecretvalue(value: LuaValueReference) -> isSecret: bool
```
Flags: secret args only when untainted

#### mapvalues
> Applies a given function over all supplied values individually, replacing the value with the result of the call.
```lua
mapvalues(func: LuaValueReference, values: LuaValueReference) -> mapped: LuaValueReference
```
Flags: secret args only when untainted

#### scrub
> Returns a transformed list of values with inputs that are either secret or are not string, number, or boolean type replaced by nil values.
```lua
scrub(values: LuaValueReference) -> scrubbed: LuaValueReference
```
Flags: secret args only when untainted

#### scrubsecretvalues
> Returns a transformed list of values with inputs that are secret values replaced by nil values.
```lua
scrubsecretvalues(values: LuaValueReference) -> scrubbed: LuaValueReference
```
Flags: secret args only when untainted

#### secretunwrap
> Unwraps all supplied secrets, converting them back to regular values.
```lua
secretunwrap(values: LuaValueReference) -> unwrapped: LuaValueReference
```
Flags: restricted, secret args only when untainted

#### secretwrap
> Converts all supplied values to secret values, preventing most operations on them from occurring on tainted code paths.
```lua
secretwrap(values: LuaValueReference) -> wrapped: LuaValueReference
```
Flags: secret args only when untainted

#### securecallmethod
> Invokes a named method on an object with a secure call barrier that prevents errors or taint from function lookup and execution from propagating to the caller.
```lua
securecallmethod(object: LuaValueReference, method: cstring, arguments: LuaValueReference) -> results: LuaValueReference
```
Flags: secret args only when untainted

#### securecopy
> Securely copies a Lua value. Tables are deep-copied with recursive and shared references preserved. Copied values receive the current execution taint.
```lua
securecopy(value: LuaValueReference?, options: SecureCopyOptions?) -> copy: LuaValueReference
```
Flags: secret args only when untainted

#### settablesecurity
```lua
settablesecurity(table: LuaValueVariant, option: TableSecurityOption)
```
Flags: restricted, secret args only when untainted

## Tables (enums and structures)

### CreateFrameOptions (Structure)
| Field | Type | Notes |
|---|---|---|
| `frameType` | cstring |  |
| `name` | cstring? |  |
| `parent` | SimpleFrame? |  |
| `inherits` | cstring[]? |  |
| `id` | number? |  |
| `forbidden` | bool | default False |
| `hidden` | bool | default False |

### EventCallbackType (CallbackType)

### ScriptBucketThrottleLimits (Structure)
| Field | Type | Notes |
|---|---|---|
| `luaScriptBucketThrottleMaxMsPerSecondNormal` | number |  |
| `luaScriptBucketThrottleMaxMsPerSecondRestricted` | number |  |
| `luaScriptBucketThrottleMaxMsBurstNormal` | number |  |
| `luaScriptBucketThrottleMaxMsBurstRestricted` | number |  |

### SecureCopyOptions (Structure)
| Field | Type | Notes |
|---|---|---|
| `maxTraversalDepth` | number | default 100; Maximum table nesting depth allowed during recursive copying. |
| `wrapUntrustedFunctions` | bool | default True; Wrap function values in secure closures that call through using the original function taint. |
| `permitScriptObjects` | bool | default False; If true, preserve references to script objects in the copied output. By default, script objects will raise an error. |

### SecureDelegateOptions (Structure)
| Field | Type | Notes |
|---|---|---|
| `wrapUntrustedFunctions` | bool | default True; Wrap function arguments in secure closures that call through using the original function taint. |

### TableSecurityOption (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `DisallowTaintedAccess` | TableSecurityOption | = 0 |
| `DisallowSecretKeys` | TableSecurityOption | = 1 |
| `SecretWrapContents` | TableSecurityOption | = 2 |

