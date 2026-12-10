# SimpleAnimatableObjectAPI (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `CreateAnimationGroup([name], [templateName])` | group | no secret args |
| `GetAnimationGroups()` | groups |  |
| `StopAnimating()` |  |  |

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

