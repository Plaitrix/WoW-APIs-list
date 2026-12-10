# UIMacros (`C_Macro`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Macro.GetMacroName(macroId)` | name | ✅ | ✅ |  |
| `C_Macro.GetSelectedMacroIcon(macroId)` | textureNum | ✅ | ✅ |  |
| `C_Macro.RunMacroText(text, button)` |  | ✅ | ✅ | restricted |
| `C_Macro.SetMacroExecuteLineCallback(cb)` |  | ✅ | ✅ | restricted |

### Signatures

#### C_Macro.GetMacroName
```lua
C_Macro.GetMacroName(macroId: luaIndex) -> name: cstring?
```
Flags: secret args only when untainted

#### C_Macro.GetSelectedMacroIcon
```lua
C_Macro.GetSelectedMacroIcon(macroId: luaIndex) -> textureNum: fileID
```
Flags: secret args only when untainted

#### C_Macro.RunMacroText
```lua
C_Macro.RunMacroText(text: cstring, button: cstring)
```
Flags: restricted, secret args only when untainted

#### C_Macro.SetMacroExecuteLineCallback
```lua
C_Macro.SetMacroExecuteLineCallback(cb: MacroExecuteLineCallback)
```
Flags: restricted, secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `UPDATE_MACROS` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### MacroExecuteLineCallback (CallbackType)

