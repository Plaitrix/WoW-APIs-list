# KeyBindings (`C_KeyBindings`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_KeyBindings.ActivateBindingContext(newContext)` |  | ✅ | ✅ | restricted |
| `C_KeyBindings.DeactivateBindingContext(context)` |  | ✅ | ✅ | restricted |
| `C_KeyBindings.GetBindingByKey(action, [context])` | binding | ✅ | ✅ |  |
| `C_KeyBindings.GetBindingContextForAction(action)` | context | ✅ | ✅ |  |
| `C_KeyBindings.GetBindingIndex(action)` | bindingIndex | ✅ | ✅ |  |
| `C_KeyBindings.GetCustomBindingType(bindingIndex)` | customBindingType | ✅ | ✅ |  |
| `C_KeyBindings.GetSearchTagsForAction(action)` | searchTags | ✅ | ✅ |  |
| `C_KeyBindings.GetTurnStrafeStyle()` | style | ✅ | ✅ |  |
| `C_KeyBindings.IsBindingContextActive(context)` | isActive | ✅ | ✅ |  |
| `C_KeyBindings.SetTurnStrafeStyle(style)` |  | ✅ | ✅ |  |
| `C_KeyBindings.UpdateTurnStrafeBindingsForCharacter()` |  | ✅ | ✅ |  |

### Signatures

#### C_KeyBindings.ActivateBindingContext
```lua
C_KeyBindings.ActivateBindingContext(newContext: BindingContext)
```
Flags: restricted, secret args only when untainted

#### C_KeyBindings.DeactivateBindingContext
```lua
C_KeyBindings.DeactivateBindingContext(context: BindingContext)
```
Flags: restricted, secret args only when untainted

#### C_KeyBindings.GetBindingByKey
```lua
C_KeyBindings.GetBindingByKey(action: cstring, context: BindingContext?) -> binding: cstring
```
Flags: secret args only when untainted

#### C_KeyBindings.GetBindingContextForAction
```lua
C_KeyBindings.GetBindingContextForAction(action: cstring) -> context: BindingContext?
```
Flags: secret args only when untainted

#### C_KeyBindings.GetBindingIndex
```lua
C_KeyBindings.GetBindingIndex(action: cstring) -> bindingIndex: luaIndex?
```
Flags: secret args only when untainted

#### C_KeyBindings.GetCustomBindingType
```lua
C_KeyBindings.GetCustomBindingType(bindingIndex: luaIndex) -> customBindingType: CustomBindingType?
```
Flags: secret args only when untainted

#### C_KeyBindings.GetSearchTagsForAction
```lua
C_KeyBindings.GetSearchTagsForAction(action: cstring) -> searchTags: string[]?
```
Flags: secret args only when untainted

#### C_KeyBindings.GetTurnStrafeStyle
```lua
C_KeyBindings.GetTurnStrafeStyle() -> style: TurnStrafeStyle
```

#### C_KeyBindings.IsBindingContextActive
```lua
C_KeyBindings.IsBindingContextActive(context: BindingContext) -> isActive: bool
```
Flags: secret args only when untainted

#### C_KeyBindings.SetTurnStrafeStyle
> Can only set to Modern or Legacy.
```lua
C_KeyBindings.SetTurnStrafeStyle(style: TurnStrafeStyle)
```
Flags: secret args only when untainted

#### C_KeyBindings.UpdateTurnStrafeBindingsForCharacter
```lua
C_KeyBindings.UpdateTurnStrafeBindingsForCharacter()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `BINDINGS_LOADED` |  | ✅ | ✅ |  |
| `MODIFIER_STATE_CHANGED` | key, down | ✅ | ✅ |  |
| `NOTIFY_TURN_STRAFE_CHANGE` |  | ✅ | ✅ |  |
| `UPDATE_BINDINGS` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### BindingContext (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | BindingContext | = 0 |
| `HousingEditor` | BindingContext | = 1 |
| `HousingEditorBasicDecorMode` | BindingContext | = 2 |
| `HousingEditorExpertDecorMode` | BindingContext | = 3 |
| `HousingEditorCustomizeMode` | BindingContext | = 4 |
| `HousingEditorCleanupMode` | BindingContext | = 5 |
| `HousingEditorLayoutMode` | BindingContext | = 6 |
| `HousingEditorBasicAndExpertDecorMode` | BindingContext | = 7 |
| `HousingEditorExteriorCustomizationMode` | BindingContext | = 8 |
| `GamepadModeInGameCore` | BindingContext | = 9 |

### BindingSet (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Default` | BindingSet | = 0 |
| `Account` | BindingSet | = 1 |
| `Character` | BindingSet | = 2 |
| `Current` | BindingSet | = 3 |

### CustomBindingType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `VoicePushToTalk` | CustomBindingType | = 0 |

### InputCommandCallback (CallbackType)

### TurnStrafeStyle (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Modern` | TurnStrafeStyle | = 0 |
| `Legacy` | TurnStrafeStyle | = 1 |
| `Custom` | TurnStrafeStyle | = 2 |

