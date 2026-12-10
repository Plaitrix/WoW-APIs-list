# PingManager (`C_Ping`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Ping.GetCooldownInfo()` | cooldownInfo | ✅ | ✅ |  |
| `C_Ping.GetDefaultPingOptions()` | pingTypes | ✅ | ✅ |  |
| `C_Ping.GetTextureKitForType(type)` | uiTextureKitID | ✅ | ✅ |  |
| `C_Ping.IsPingSystemEnabled()` | isEnabled | ✅ | ✅ |  |
| `C_Ping.SendMacroPing(macroInfo)` |  | ✅ | ✅ | restricted |
| `C_Ping.TogglePingListener(down)` |  | ✅ | ✅ | restricted |

### Signatures

#### C_Ping.GetCooldownInfo
```lua
C_Ping.GetCooldownInfo() -> cooldownInfo: PingCooldownInfo
```

#### C_Ping.GetDefaultPingOptions
```lua
C_Ping.GetDefaultPingOptions() -> pingTypes: PingTypeInfo[]
```

#### C_Ping.GetTextureKitForType
```lua
C_Ping.GetTextureKitForType(type: PingSubjectType) -> uiTextureKitID: textureKit
```
Flags: secret args only when untainted

#### C_Ping.IsPingSystemEnabled
```lua
C_Ping.IsPingSystemEnabled() -> isEnabled: bool
```

#### C_Ping.SendMacroPing
```lua
C_Ping.SendMacroPing(macroInfo: PingMacroInfo)
```
Flags: restricted, secret args only when untainted

#### C_Ping.TogglePingListener
```lua
C_Ping.TogglePingListener(down: bool)
```
Flags: restricted, secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `PING_SYSTEM_ERROR` | error | ✅ | ✅ |  |

## Tables (enums and structures)

### PingTypeInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `orderIndex` | number |  |
| `type` | PingSubjectType |  |
| `uiTextureKitID` | textureKit |  |

