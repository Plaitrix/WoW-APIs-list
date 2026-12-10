# TargetScript (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `AssistUnit(name, exactMatch)` |  | ✅ | ✅ | restricted |
| `AttackTarget()` |  | ✅ | ✅ |  |
| `ClearFocus()` |  | ✅ | ✅ |  |
| `ClearTarget()` | willMakeChange | ✅ | ✅ |  |
| `FocusUnit(name)` |  | ✅ | ✅ | restricted |
| `IsTargetLoose()` | isTargetLoose | ✅ | ✅ |  |
| `SetPreferredGamepadInteractTarget([unit])` |  | ✅ | ✅ | restricted |
| `TargetDirectionEnemy(facing, [coneAngle])` |  | ✅ | ✅ |  |
| `TargetDirectionFinished()` |  | ✅ | ✅ |  |
| `TargetDirectionFriend(facing, [coneAngle])` |  | ✅ | ✅ |  |
| `TargetLastEnemy()` |  | ✅ | ✅ |  |
| `TargetLastFriend()` |  | ✅ | ✅ |  |
| `TargetLastTarget()` |  | ✅ | ✅ |  |
| `TargetNearest(reverse)` |  | ✅ | ✅ |  |
| `TargetNearestEnemy(reverse)` |  | ✅ | ✅ |  |
| `TargetNearestEnemyPlayer(reverse)` |  | ✅ | ✅ |  |
| `TargetNearestFriend(reverse)` |  | ✅ | ✅ |  |
| `TargetNearestFriendPlayer(reverse)` |  | ✅ | ✅ |  |
| `TargetNearestPartyMember(reverse)` |  | ✅ | ✅ |  |
| `TargetNearestRaidMember(reverse)` |  | ✅ | ✅ |  |
| `TargetPriorityHighlightEnd()` |  | ✅ | ✅ |  |
| `TargetPriorityHighlightStart(useStartDelay)` |  | ✅ | ✅ |  |
| `TargetToggle()` |  | ✅ | ✅ | restricted |
| `TargetUnit(name, exactMatch)` |  | ✅ | ✅ | restricted |

### Signatures

#### AssistUnit
```lua
AssistUnit(name: cstring, exactMatch: bool)
```
Flags: restricted, secret args only when untainted

#### AttackTarget
```lua
AttackTarget()
```

#### ClearFocus
```lua
ClearFocus()
```

#### ClearTarget
```lua
ClearTarget() -> willMakeChange: bool
```

#### FocusUnit
```lua
FocusUnit(name: cstring)
```
Flags: restricted, secret args only when untainted

#### IsTargetLoose
```lua
IsTargetLoose() -> isTargetLoose: bool
```

#### SetPreferredGamepadInteractTarget
```lua
SetPreferredGamepadInteractTarget(unit: UnitToken?)
```
Flags: restricted, secret args only when untainted

#### TargetDirectionEnemy
```lua
TargetDirectionEnemy(facing: number, coneAngle: number?)
```
Flags: secret args only when untainted

#### TargetDirectionFinished
```lua
TargetDirectionFinished()
```

#### TargetDirectionFriend
```lua
TargetDirectionFriend(facing: number, coneAngle: number?)
```
Flags: secret args only when untainted

#### TargetLastEnemy
```lua
TargetLastEnemy()
```

#### TargetLastFriend
```lua
TargetLastFriend()
```

#### TargetLastTarget
```lua
TargetLastTarget()
```

#### TargetNearest
```lua
TargetNearest(reverse: bool)
```
Flags: secret args only when untainted

#### TargetNearestEnemy
```lua
TargetNearestEnemy(reverse: bool)
```
Flags: secret args only when untainted

#### TargetNearestEnemyPlayer
```lua
TargetNearestEnemyPlayer(reverse: bool)
```
Flags: secret args only when untainted

#### TargetNearestFriend
```lua
TargetNearestFriend(reverse: bool)
```
Flags: secret args only when untainted

#### TargetNearestFriendPlayer
```lua
TargetNearestFriendPlayer(reverse: bool)
```
Flags: secret args only when untainted

#### TargetNearestPartyMember
```lua
TargetNearestPartyMember(reverse: bool)
```
Flags: secret args only when untainted

#### TargetNearestRaidMember
```lua
TargetNearestRaidMember(reverse: bool)
```
Flags: secret args only when untainted

#### TargetPriorityHighlightEnd
```lua
TargetPriorityHighlightEnd()
```

#### TargetPriorityHighlightStart
```lua
TargetPriorityHighlightStart(useStartDelay: bool)
```
Flags: secret args only when untainted

#### TargetToggle
```lua
TargetToggle()
```
Flags: restricted

#### TargetUnit
```lua
TargetUnit(name: cstring, exactMatch: bool)
```
Flags: restricted, secret args only when untainted

