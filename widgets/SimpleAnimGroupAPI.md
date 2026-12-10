# SimpleAnimGroupAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `CreateAnimation([animationType], [name], [templateName])` | anim | ✅ | ✅ | no secret args |
| `Finish()` |  | ✅ | ✅ |  |
| `GetAnimationSpeedMultiplier()` | animationSpeedMultiplier | ✅ | ✅ |  |
| `GetAnimations()` | anims | ✅ | ✅ |  |
| `GetDuration()` | durationSec | ✅ | ✅ |  |
| `GetElapsed()` | elapsedSec | ✅ | ✅ |  |
| `GetLoopState()` | loopState | ✅ | ✅ |  |
| `GetLooping()` | loopType | ✅ | ✅ |  |
| `GetProgress()` | progress | ✅ | ✅ |  |
| `GetScript(scriptTypeName, bindingType)` | script | ✅ | ✅ |  |
| `HasScript(scriptName)` | hasScript | ✅ | ✅ | secret for aspect: Enum.SecretAspect.ObjectType |
| `HookScript(scriptTypeName, script, bindingType)` | success | ✅ | ✅ |  |
| `IsDone()` | isDone | ✅ | ✅ |  |
| `IsPaused()` | isPaused | ✅ | ✅ |  |
| `IsPendingFinish()` | isPendingFinish | ✅ | ✅ |  |
| `IsPlaying()` | isPlaying | ✅ | ✅ |  |
| `IsReverse()` | isReverse | ✅ | ✅ |  |
| `IsSetToFinalAlpha()` | isSetToFinalAlpha | ✅ | ✅ |  |
| `Pause()` |  | ✅ | ✅ |  |
| `Play(reverse, offset)` |  | ✅ | ✅ |  |
| `RemoveAnimations()` |  | ✅ | ✅ |  |
| `Restart(reverse, offset)` |  | ✅ | ✅ |  |
| `SetAnimationSpeedMultiplier(animationSpeedMultiplier)` |  | ✅ | ✅ |  |
| `SetLooping(loopType)` |  | ✅ | ✅ | no secret args |
| `SetPlaying(play)` |  | ✅ | ✅ |  |
| `SetScript(scriptTypeName, [script])` |  | ✅ | ✅ |  |
| `SetToFinalAlpha(setToFinalAlpha)` |  | ✅ | ✅ |  |
| `Stop()` |  | ✅ | ✅ |  |

### Signatures

#### CreateAnimation
```lua
CreateAnimation(animationType: cstring?, name: cstring?, templateName: cstring?) -> anim: SimpleAnim
```
Flags: no secret args

#### Finish
```lua
Finish()
```

#### GetAnimationSpeedMultiplier
```lua
GetAnimationSpeedMultiplier() -> animationSpeedMultiplier: number
```

#### GetAnimations
```lua
GetAnimations() -> anims: SimpleAnim
```

#### GetDuration
```lua
GetDuration() -> durationSec: number
```

#### GetElapsed
```lua
GetElapsed() -> elapsedSec: number
```

#### GetLoopState
```lua
GetLoopState() -> loopState: cstring
```

#### GetLooping
```lua
GetLooping() -> loopType: LoopType
```

#### GetProgress
```lua
GetProgress() -> progress: number
```

#### GetScript
```lua
GetScript(scriptTypeName: ScriptTypeName, bindingType: ScriptBindingType) -> script: LuaFunctionReference
```
Flags: secret args only when untainted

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

#### IsDone
```lua
IsDone() -> isDone: bool
```

#### IsPaused
```lua
IsPaused() -> isPaused: bool
```

#### IsPendingFinish
```lua
IsPendingFinish() -> isPendingFinish: bool
```

#### IsPlaying
```lua
IsPlaying() -> isPlaying: bool
```

#### IsReverse
```lua
IsReverse() -> isReverse: bool
```

#### IsSetToFinalAlpha
```lua
IsSetToFinalAlpha() -> isSetToFinalAlpha: bool
```

#### Pause
```lua
Pause()
```

#### Play
```lua
Play(reverse: bool, offset: number)
```
Flags: secret args only when untainted

#### RemoveAnimations
```lua
RemoveAnimations()
```

#### Restart
```lua
Restart(reverse: bool, offset: number)
```
Flags: secret args only when untainted

#### SetAnimationSpeedMultiplier
```lua
SetAnimationSpeedMultiplier(animationSpeedMultiplier: number)
```
Flags: secret args only when untainted

#### SetLooping
```lua
SetLooping(loopType: LoopType)
```
Flags: no secret args

#### SetPlaying
```lua
SetPlaying(play: bool)
```
Flags: secret args only when untainted

#### SetScript
```lua
SetScript(scriptTypeName: ScriptTypeName, script: LuaFunctionReference?)
```
Flags: secret args only when untainted

#### SetToFinalAlpha
```lua
SetToFinalAlpha(setToFinalAlpha: bool)
```
Flags: secret args only when untainted

#### Stop
```lua
Stop()
```

