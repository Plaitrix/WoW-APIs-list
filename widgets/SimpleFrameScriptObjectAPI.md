# SimpleFrameScriptObjectAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `AddAccessRestrictions(restrictions)` |  | ✅ | ✅ | no secret args, restricted |
| `AddForbiddenAspects(aspects)` |  | ✅ | ✅ | no secret args, restricted |
| `AddSecretAspect(aspect)` |  | ✅ | ✅ | restricted |
| `CanBeAccessedInContext()` | canAccess | ✅ | ✅ | secret for aspect: 1 |
| `GetAccessRestrictions()` | restrictions | ✅ | ✅ | secret for aspect: 1 |
| `GetForbiddenAspects()` | aspects | ✅ | ✅ | secret for aspect: 1 |
| `GetInheritableForbiddenAspects(path)` | aspects | ✅ | ✅ | no secret args, secret for aspect: 1 |
| `GetName()` | name | ✅ | ✅ | secret for aspect: 1 |
| `GetObjectTable()` | objectTable | ✅ | ✅ |  |
| `GetObjectType()` | objectType | ✅ | ✅ | secret for aspect: 1 |
| `HasAccessConstraints()` | hasAccessConstraints | ✅ | ✅ | secret for aspect: 1 |
| `HasAnyAccessRestrictions([restrictions])` | hasAnyAccessRestriction | ✅ | ✅ | secret for aspect: 1 |
| `HasAnyForbiddenAspects([aspects])` | hasAnyForbiddenAspect | ✅ | ✅ | secret for aspect: 1 |
| `HasAnySecretAspect()` | hasSecretAspect | ✅ | ✅ | secret for aspect: 1 |
| `HasSecretAspect(aspect)` | hasSecretAspect | ✅ | ✅ | secret for aspect: 1 |
| `HasSecretValues()` | hasSecretValues | ✅ | ✅ | secret for aspect: 1 |
| `IsForbidden()` | isForbidden | ✅ | ✅ | secret for aspect: 1 |
| `IsObjectType(objectType)` | isType | ✅ | ✅ | secret for aspect: 1 |
| `IsPreventingSecretValues()` | isPreventingSecretValues | ✅ | ✅ | secret for aspect: 1 |
| `SetForbidden()` |  | ✅ | ✅ | restricted |
| `SetToDefaults()` |  | ✅ | ✅ | protected |

### Signatures

#### AddAccessRestrictions
> Adds access restrictions to a script object, preventing it from being used in API calls when enforced.
```lua
AddAccessRestrictions(restrictions: ScriptObjectAccessRestriction)
```
Flags: no secret args, restricted

#### AddForbiddenAspects
> Adds forbidden aspects to a script object, restricting access to various functionalities such as script bindings.
```lua
AddForbiddenAspects(aspects: ForbiddenAspect)
```
Flags: no secret args, restricted

#### AddSecretAspect
```lua
AddSecretAspect(aspect: SecretAspect)
```
Flags: restricted, secret args only when untainted

#### CanBeAccessedInContext
> Returns whether the current Lua execution context has permission to access this object.
```lua
CanBeAccessedInContext() -> canAccess: bool
```
Flags: secret for aspect: 1

#### GetAccessRestrictions
> Returns the mask of all access restrictions applied to this object.
```lua
GetAccessRestrictions() -> restrictions: ScriptObjectAccessRestriction
```
Flags: secret for aspect: 1

#### GetForbiddenAspects
> Returns the mask of all forbidden aspects applied to this object.
```lua
GetForbiddenAspects() -> aspects: ForbiddenAspect
```
Flags: secret for aspect: 1

#### GetInheritableForbiddenAspects
> Returns the mask of all forbidden aspects applied to this object that can propagate to others.
```lua
GetInheritableForbiddenAspects(path: ScriptObjectPropagationPath) -> aspects: ForbiddenAspect
```
Flags: no secret args, secret for aspect: 1

#### GetName
```lua
GetName() -> name: cstring
```
Flags: secret for aspect: 1

#### GetObjectTable
```lua
GetObjectTable() -> objectTable: FrameScriptObject
```

#### GetObjectType
```lua
GetObjectType() -> objectType: cstring
```
Flags: secret for aspect: 1

#### HasAccessConstraints
> Returns whether this object has any access constraints that may limit access from some Lua execution contexts.
```lua
HasAccessConstraints() -> hasAccessConstraints: bool
```
Flags: secret for aspect: 1

#### HasAnyAccessRestrictions
> Returns true if this object has any of the supplied access restrictions applied.
```lua
HasAnyAccessRestrictions(restrictions: ScriptObjectAccessRestriction?) -> hasAnyAccessRestriction: bool
```
Flags: secret for aspect: 1, secret args only when untainted

#### HasAnyForbiddenAspects
> Returns true if this object has any of the supplied forbidden aspects added.
```lua
HasAnyForbiddenAspects(aspects: ForbiddenAspect?) -> hasAnyForbiddenAspect: bool
```
Flags: secret for aspect: 1, secret args only when untainted

#### HasAnySecretAspect
```lua
HasAnySecretAspect() -> hasSecretAspect: bool
```
Flags: secret for aspect: 1

#### HasSecretAspect
```lua
HasSecretAspect(aspect: SecretAspect) -> hasSecretAspect: bool
```
Flags: secret for aspect: 1, secret args only when untainted

#### HasSecretValues
```lua
HasSecretValues() -> hasSecretValues: bool
```
Flags: secret for aspect: 1

#### IsForbidden
> Returns whether this object has been explicitly marked as forbidden.
```lua
IsForbidden() -> isForbidden: bool
```
Flags: secret for aspect: 1

#### IsObjectType
```lua
IsObjectType(objectType: cstring) -> isType: bool
```
Flags: secret for aspect: 1, secret args only when untainted

#### IsPreventingSecretValues
```lua
IsPreventingSecretValues() -> isPreventingSecretValues: bool
```
Flags: secret for aspect: 1

#### SetForbidden
```lua
SetForbidden()
```
Flags: restricted

#### SetToDefaults
> Reset all script accessible values to their default values. If possible, clears secret states.
```lua
SetToDefaults()
```
Flags: protected

