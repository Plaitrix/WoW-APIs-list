# SimpleAnimatableObjectAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `CreateAnimationGroup([name], [templateName])` | group | ✅ | ✅ | no secret args |
| `GetAnimationGroups()` | groups | ✅ | ✅ |  |
| `StopAnimating()` |  | ✅ | ✅ |  |

### Signatures

#### CreateAnimationGroup
```lua
CreateAnimationGroup(name: cstring?, templateName: cstring?) -> group: SimpleAnimGroup
```
Flags: no secret args

#### GetAnimationGroups
```lua
GetAnimationGroups() -> groups: SimpleAnimGroup
```

#### StopAnimating
```lua
StopAnimating()
```

