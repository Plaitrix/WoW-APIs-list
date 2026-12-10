# SimpleAnimAPI (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `GetDuration()` | durationSec |  |
| `GetElapsed()` | elapsedSec |  |
| `GetEndDelay()` | delaySec |  |
| `GetOrder()` | order |  |
| `GetProgress()` | progress |  |
| `GetRegionParent()` | region |  |
| `GetScript(scriptTypeName, bindingType)` | script |  |
| `GetSmoothProgress()` | progress |  |
| `GetSmoothing()` | weights |  |
| `GetStartDelay()` | delaySec |  |
| `GetTarget()` | target |  |
| `HasScript(scriptName)` | hasScript | secret for aspect: Enum.SecretAspect.ObjectType |
| `HookScript(scriptTypeName, script, bindingType)` | success |  |
| `IsDelaying()` | isDelaying |  |
| `IsDone()` | isDone |  |
| `IsPaused()` | isPaused |  |
| `IsPlaying()` | isPlaying |  |
| `IsStopped()` | isStopped |  |
| `Pause()` |  |  |
| `Play()` |  |  |
| `Restart()` |  |  |
| `SetChildKey(childKey)` | success |  |
| `SetDuration(durationSec, recomputeGroupDuration)` |  |  |
| `SetEndDelay(delaySec, recomputeGroupDuration)` |  | no secret args |
| `SetOrder(newOrder)` |  | no secret args |
| `SetParent(parent, [order])` |  |  |
| `SetPlaying(play)` |  | no secret args |
| `SetScript(scriptTypeName, [script])` |  |  |
| `SetSmoothProgress(durationSec)` |  | no secret args |
| `SetSmoothing(weights)` |  |  |
| `SetStartDelay(delaySec, recomputeGroupDuration)` |  |  |
| `SetTarget(target)` | success |  |
| `SetTargetKey(key)` | success |  |
| `SetTargetName(name)` | success |  |
| `SetTargetParent()` | success |  |
| `Stop()` |  |  |

### Signatures

#### GetDuration
```lua
GetDuration() -> durationSec: number
```

#### GetElapsed
```lua
GetElapsed() -> elapsedSec: number
```

#### GetEndDelay
```lua
GetEndDelay() -> delaySec: number
```

#### GetOrder
```lua
GetOrder() -> order: number
```

#### GetProgress
```lua
GetProgress() -> progress: number
```

#### GetRegionParent
```lua
GetRegionParent() -> region: CScriptObject
```

#### GetScript
```lua
GetScript(scriptTypeName: ScriptTypeName, bindingType: ScriptBindingType) -> script: LuaFunctionReference
```
Flags: secret args only when untainted

#### GetSmoothProgress
```lua
GetSmoothProgress() -> progress: number
```

#### GetSmoothing
```lua
GetSmoothing() -> weights: SmoothingType
```

#### GetStartDelay
```lua
GetStartDelay() -> delaySec: number
```

#### GetTarget
```lua
GetTarget() -> target: CScriptObject
```

#### HasScript
```lua
HasScript(scriptName: cstring) -> hasScript: bool
```
Flags: secret for aspect: Enum.SecretAspect.ObjectType, secret args only when untainted

#### HookScript
```lua
HookScript(scriptTypeName: ScriptTypeName, script: LuaFunctionReference, bindingType: ScriptBindingType) -> success: bool
```
Flags: secret args only when untainted

#### IsDelaying
```lua
IsDelaying() -> isDelaying: bool
```

#### IsDone
```lua
IsDone() -> isDone: bool
```

#### IsPaused
```lua
IsPaused() -> isPaused: bool
```

#### IsPlaying
```lua
IsPlaying() -> isPlaying: bool
```

#### IsStopped
```lua
IsStopped() -> isStopped: bool
```

#### Pause
```lua
Pause()
```

#### Play
```lua
Play()
```

#### Restart
```lua
Restart()
```

#### SetChildKey
```lua
SetChildKey(childKey: cstring) -> success: bool
```
Flags: secret args only when untainted

#### SetDuration
```lua
SetDuration(durationSec: number, recomputeGroupDuration: bool)
```
Flags: secret args only when untainted

#### SetEndDelay
```lua
SetEndDelay(delaySec: number, recomputeGroupDuration: bool)
```
Flags: no secret args

#### SetOrder
```lua
SetOrder(newOrder: number)
```
Flags: no secret args

#### SetParent
```lua
SetParent(parent: SimpleAnimGroup, order: number?)
```
Flags: secret args only when untainted

#### SetPlaying
```lua
SetPlaying(play: bool)
```
Flags: no secret args

#### SetScript
```lua
SetScript(scriptTypeName: ScriptTypeName, script: LuaFunctionReference?)
```
Flags: secret args only when untainted

#### SetSmoothProgress
```lua
SetSmoothProgress(durationSec: number)
```
Flags: no secret args

#### SetSmoothing
```lua
SetSmoothing(weights: SmoothingType)
```
Flags: secret args only when untainted

#### SetStartDelay
```lua
SetStartDelay(delaySec: number, recomputeGroupDuration: bool)
```
Flags: secret args only when untainted

#### SetTarget
```lua
SetTarget(target: CScriptObject) -> success: bool
```
Flags: secret args only when untainted

#### SetTargetKey
```lua
SetTargetKey(key: cstring) -> success: bool
```
Flags: secret args only when untainted

#### SetTargetName
```lua
SetTargetName(name: cstring) -> success: bool
```
Flags: secret args only when untainted

#### SetTargetParent
```lua
SetTargetParent() -> success: bool
```

#### Stop
```lua
Stop()
```

