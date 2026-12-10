# SimpleObjectAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `ClearParentKey()` |  | ✅ | ✅ |  |
| `GetDebugName(preferParentKey)` | debugName | ✅ | ✅ |  |
| `GetParent()` | parent | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Hierarchy |
| `GetParentKey()` | parentKey | ✅ | ✅ |  |
| `SetParentKey(parentKey, clearOtherKeys)` |  | ✅ | ✅ |  |

### Signatures

#### ClearParentKey
```lua
ClearParentKey()
```

#### GetDebugName
```lua
GetDebugName(preferParentKey: bool) -> debugName: string
```
Flags: secret args only when untainted

#### GetParent
```lua
GetParent() -> parent: CScriptObject
```
Flags: secret for aspect: Enum.SecretAspect.Hierarchy

#### GetParentKey
```lua
GetParentKey() -> parentKey: cstring
```

#### SetParentKey
```lua
SetParentKey(parentKey: cstring, clearOtherKeys: bool)
```
Flags: secret args only when untainted

