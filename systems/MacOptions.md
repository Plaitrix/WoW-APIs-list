# MacOptions (`C_MacOptions`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_MacOptions.AreOSShortcutsDisabled()` | osShortcutsDisabledCVar, osShortcutsDisabled | ✅ | ✅ |  |
| `C_MacOptions.GetGameBundleName()` | result | ✅ | ✅ |  |
| `C_MacOptions.HasNewStyleInputMonitoring()` | result | ✅ | ✅ |  |
| `C_MacOptions.IsInputMonitoringEnabled()` | result | ✅ | ✅ |  |
| `C_MacOptions.IsMicrophoneEnabled()` | result | ✅ | ✅ |  |
| `C_MacOptions.IsUniversalAccessEnabled()` | result | ✅ | ✅ |  |
| `C_MacOptions.OpenInputMonitoring()` |  | ✅ | ✅ |  |
| `C_MacOptions.OpenMicrophoneRequestDialogue()` |  | ✅ | ✅ |  |
| `C_MacOptions.OpenUniversalAccess()` |  | ✅ | ✅ |  |
| `C_MacOptions.SetOSShortcutsDisabled(disable)` |  | ✅ | ✅ |  |

### Signatures

#### C_MacOptions.AreOSShortcutsDisabled
```lua
C_MacOptions.AreOSShortcutsDisabled() -> osShortcutsDisabledCVar: bool?, osShortcutsDisabled: bool
```

#### C_MacOptions.GetGameBundleName
```lua
C_MacOptions.GetGameBundleName() -> result: cstring
```

#### C_MacOptions.HasNewStyleInputMonitoring
```lua
C_MacOptions.HasNewStyleInputMonitoring() -> result: bool
```

#### C_MacOptions.IsInputMonitoringEnabled
```lua
C_MacOptions.IsInputMonitoringEnabled() -> result: bool
```

#### C_MacOptions.IsMicrophoneEnabled
```lua
C_MacOptions.IsMicrophoneEnabled() -> result: bool
```

#### C_MacOptions.IsUniversalAccessEnabled
```lua
C_MacOptions.IsUniversalAccessEnabled() -> result: bool
```

#### C_MacOptions.OpenInputMonitoring
```lua
C_MacOptions.OpenInputMonitoring()
```

#### C_MacOptions.OpenMicrophoneRequestDialogue
```lua
C_MacOptions.OpenMicrophoneRequestDialogue()
```

#### C_MacOptions.OpenUniversalAccess
```lua
C_MacOptions.OpenUniversalAccess()
```

#### C_MacOptions.SetOSShortcutsDisabled
```lua
C_MacOptions.SetOSShortcutsDisabled(disable: bool)
```
Flags: secret args only when untainted

