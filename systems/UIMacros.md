# UIMacros (`C_Macro`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_Macro.GetMacroName(macroId)` | name |  |
| `C_Macro.GetSelectedMacroIcon(macroId)` | textureNum |  |
| `C_Macro.RunMacroText(text, button)` |  | restricted |
| `C_Macro.SetMacroExecuteLineCallback(cb)` |  | restricted |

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

| Event | Payload | Notes |
|---|---|---|
| `UPDATE_MACROS` |  |  |

## Tables (enums and structures)

### MacroExecuteLineCallback (CallbackType)

