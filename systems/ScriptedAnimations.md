# ScriptedAnimations (`C_ScriptedAnimations`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ScriptedAnimations.GetAllScriptedAnimationEffects()` | scriptedAnimationEffects | ✅ | ✅ |  |

### Signatures

#### C_ScriptedAnimations.GetAllScriptedAnimationEffects
```lua
C_ScriptedAnimations.GetAllScriptedAnimationEffects() -> scriptedAnimationEffects: ScriptedAnimationEffect[]
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `SCRIPTED_ANIMATIONS_UPDATE` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### ScriptedAnimationBehavior (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | ScriptedAnimationBehavior | = 0 |
| `TargetShake` | ScriptedAnimationBehavior | = 1 |
| `TargetKnockBack` | ScriptedAnimationBehavior | = 2 |
| `SourceRecoil` | ScriptedAnimationBehavior | = 3 |
| `SourceCollideWithTarget` | ScriptedAnimationBehavior | = 4 |
| `UIParentShake` | ScriptedAnimationBehavior | = 5 |

### ScriptedAnimationEffect (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | number |  |
| `visual` | fileID |  |
| `visualScale` | number |  |
| `duration` | number |  |
| `trajectory` | ScriptedAnimationTrajectory |  |
| `yawRadians` | number |  |
| `pitchRadians` | number |  |
| `rollRadians` | number |  |
| `offsetX` | number |  |
| `offsetY` | number |  |
| `offsetZ` | number |  |
| `animation` | number |  |
| `animationSpeed` | number |  |
| `alpha` | number |  |
| `useTargetAsSource` | bool |  |
| `startBehavior` | ScriptedAnimationBehavior? |  |
| `startSoundKitID` | number? |  |
| `finishEffectID` | number? |  |
| `finishBehavior` | ScriptedAnimationBehavior? |  |
| `finishSoundKitID` | number? |  |
| `startAlphaFade` | number? |  |
| `startAlphaFadeDuration` | number? |  |
| `endAlphaFade` | number? |  |
| `endAlphaFadeDuration` | number? |  |
| `animationStartOffset` | number? |  |
| `loopingSoundKitID` | number? |  |
| `particleOverrideScale` | number? |  |

### ScriptedAnimationFlags (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `UseTargetAsSource` | ScriptedAnimationFlags | = 1 |

### ScriptedAnimationTrajectory (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `AtSource` | ScriptedAnimationTrajectory | = 0 |
| `AtTarget` | ScriptedAnimationTrajectory | = 1 |
| `Straight` | ScriptedAnimationTrajectory | = 2 |
| `CurveLeft` | ScriptedAnimationTrajectory | = 3 |
| `CurveRight` | ScriptedAnimationTrajectory | = 4 |
| `CurveRandom` | ScriptedAnimationTrajectory | = 5 |
| `HalfwayBetween` | ScriptedAnimationTrajectory | = 6 |

