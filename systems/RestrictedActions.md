# RestrictedActions (`C_RestrictedActions`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_RestrictedActions.CheckAllowProtectedFunctions(object, silent)` | protectedFunctionsAllowed |  |
| `C_RestrictedActions.GetAddOnRestrictionState(type)` | state |  |
| `C_RestrictedActions.InCombatLockdown()` | inCombatLockdown |  |
| `C_RestrictedActions.IsAddOnRestrictionActive(type)` | active |  |

### Signatures

#### C_RestrictedActions.CheckAllowProtectedFunctions
> Returns true if the calling context has permissions to call protected functions on the supplied object.
```lua
C_RestrictedActions.CheckAllowProtectedFunctions(object: FrameScriptObject, silent: bool) -> protectedFunctionsAllowed: bool
```
Flags: secret args only when untainted

#### C_RestrictedActions.GetAddOnRestrictionState
> Returns the current state of an addon restriction type.
```lua
C_RestrictedActions.GetAddOnRestrictionState(type: AddOnRestrictionType) -> state: AddOnRestrictionState
```
Flags: secret args only when untainted

#### C_RestrictedActions.InCombatLockdown
```lua
C_RestrictedActions.InCombatLockdown() -> inCombatLockdown: bool
```

#### C_RestrictedActions.IsAddOnRestrictionActive
> Returns true if an addon restriction type is in an active state. Will always return false during dispatch of ADDON_RESTRICTION_STATE_CHANGED.
```lua
C_RestrictedActions.IsAddOnRestrictionActive(type: AddOnRestrictionType) -> active: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `ADDON_ACTION_BLOCKED` | isTainted, function |  |
| `ADDON_ACTION_FORBIDDEN` | isTainted, function |  |
| `ADDON_RESTRICTION_STATE_CHANGED` | type, state |  |
| `MACRO_ACTION_BLOCKED` | function |  |
| `MACRO_ACTION_FORBIDDEN` | function |  |

