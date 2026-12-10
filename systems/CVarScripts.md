# CVarScripts (`C_CVar`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_CVar.AreCVarsLoaded()` | loaded | ✅ | ✅ |  |
| `C_CVar.GetCVar(name)` | value | ✅ | ✅ | no secret args |
| `C_CVar.GetCVarBitfield(name, index)` | value | ✅ | ✅ | no secret args |
| `C_CVar.GetCVarBool(name)` | value | ✅ | ✅ | no secret args |
| `C_CVar.GetCVarDefault(name)` | defaultValue | ✅ | ✅ | no secret args |
| `C_CVar.GetCVarInfo(name)` | value, defaultValue, isStoredServerAccount, isStoredServerCharacter, isLockedFromUser, isSecure, isReadOnly | ✅ | ✅ | no secret args |
| `C_CVar.RegisterCVar(name, [value])` |  | ✅ | ✅ | no secret args |
| `C_CVar.RemoveTempCVar(name)` |  | ✅ | ✅ | no secret args |
| `C_CVar.ResetTestCVars()` |  | ✅ | ✅ |  |
| `C_CVar.SetCVar(name, [value])` | success | ✅ | ✅ | no secret args |
| `C_CVar.SetCVarBitfield(name, index, value)` | success | ✅ | ✅ | no secret args |
| `C_CVar.SetTempCVar(name, [value])` |  | ✅ | ✅ | no secret args |

### Signatures

#### C_CVar.AreCVarsLoaded
```lua
C_CVar.AreCVarsLoaded() -> loaded: bool
```

#### C_CVar.GetCVar
```lua
C_CVar.GetCVar(name: cstring) -> value: string?
```
Flags: no secret args

#### C_CVar.GetCVarBitfield
```lua
C_CVar.GetCVarBitfield(name: cstring, index: luaIndex) -> value: bool?
```
Flags: no secret args

#### C_CVar.GetCVarBool
```lua
C_CVar.GetCVarBool(name: cstring) -> value: bool?
```
Flags: no secret args

#### C_CVar.GetCVarDefault
```lua
C_CVar.GetCVarDefault(name: cstring) -> defaultValue: string?
```
Flags: no secret args

#### C_CVar.GetCVarInfo
```lua
C_CVar.GetCVarInfo(name: cstring) -> value: cstring, defaultValue: cstring, isStoredServerAccount: bool, isStoredServerCharacter: bool, isLockedFromUser: bool, isSecure: bool, isReadOnly: bool
```
Flags: no secret args

#### C_CVar.RegisterCVar
```lua
C_CVar.RegisterCVar(name: cstring, value: cstring?)
```
Flags: no secret args

#### C_CVar.RemoveTempCVar
```lua
C_CVar.RemoveTempCVar(name: cstring)
```
Flags: no secret args

#### C_CVar.ResetTestCVars
```lua
C_CVar.ResetTestCVars()
```

#### C_CVar.SetCVar
```lua
C_CVar.SetCVar(name: cstring, value: cstring?) -> success: bool
```
Flags: no secret args

#### C_CVar.SetCVarBitfield
```lua
C_CVar.SetCVarBitfield(name: cstring, index: luaIndex, value: bool) -> success: bool
```
Flags: no secret args

#### C_CVar.SetTempCVar
```lua
C_CVar.SetTempCVar(name: cstring, value: cstring?)
```
Flags: no secret args

## Tables (enums and structures)

### CVarInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `value` | cstring |  |
| `defaultValue` | cstring |  |
| `isStoredServerAccount` | bool |  |
| `isStoredServerCharacter` | bool |  |
| `isLockedFromUser` | bool |  |
| `isSecure` | bool |  |
| `isReadOnly` | bool |  |

