# SimpleObjectAPI (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `ClearParentKey()` |  |  |
| `GetDebugName(preferParentKey)` | debugName |  |
| `GetParent()` | parent | secret for aspect: Enum.SecretAspect.Hierarchy |
| `GetParentKey()` | parentKey |  |
| `SetParentKey(parentKey, clearOtherKeys)` |  |  |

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

