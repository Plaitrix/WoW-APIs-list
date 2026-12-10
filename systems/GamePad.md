# GamePad (`C_GamePad`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_GamePad.AddSDLMapping(platform, mapping)` | success | ✅ | ✅ | restricted |
| `C_GamePad.ApplyConfigs()` |  | ✅ | ✅ | restricted |
| `C_GamePad.AxisIndexToConfigName(axisIndex)` | configName | ✅ | ✅ |  |
| `C_GamePad.ButtonBindingToIndex(bindingName)` | buttonIndex | ✅ | ✅ |  |
| `C_GamePad.ButtonIndexToBinding(buttonIndex)` | bindingName | ✅ | ✅ |  |
| `C_GamePad.ButtonIndexToConfigName(buttonIndex)` | configName | ✅ | ✅ |  |
| `C_GamePad.ClearLedColor()` |  | ✅ | ✅ |  |
| `C_GamePad.DeleteConfig(configID)` |  | ✅ | ✅ | restricted |
| `C_GamePad.GetActiveDeviceID()` | deviceID | ✅ | ✅ |  |
| `C_GamePad.GetAllConfigIDs()` | configIDs | ✅ | ✅ |  |
| `C_GamePad.GetAllDeviceIDs()` | deviceIDs | ✅ | ✅ |  |
| `C_GamePad.GetAllowHoverEventsWithFreeLook()` | enabled | ✅ | ✅ |  |
| `C_GamePad.GetCombinedDeviceID()` | deviceID | ✅ | ✅ |  |
| `C_GamePad.GetConfig(configID)` | config | ✅ | ✅ |  |
| `C_GamePad.GetDeviceMappedState([deviceID])` | state | ✅ | ✅ |  |
| `C_GamePad.GetDeviceRawState(deviceID)` | rawState | ✅ | ✅ |  |
| `C_GamePad.GetLedColor()` | color | ✅ | ✅ |  |
| `C_GamePad.GetPowerLevel([deviceID])` | powerLevel | ✅ | ✅ |  |
| `C_GamePad.IsEnabled()` | enabled | ✅ | ✅ |  |
| `C_GamePad.SetAllowHoverEventsWithFreeLook(enable)` |  | ✅ | ✅ |  |
| `C_GamePad.SetConfig(config)` |  | ✅ | ✅ | restricted |
| `C_GamePad.SetLedColor(color)` |  | ✅ | ✅ |  |
| `C_GamePad.SetVibration(vibrationType, intensity)` |  | ✅ | ✅ |  |
| `C_GamePad.StickIndexToConfigName(stickIndex)` | configName | ✅ | ✅ |  |
| `C_GamePad.StopVibration()` |  | ✅ | ✅ |  |

### Signatures

#### C_GamePad.AddSDLMapping
```lua
C_GamePad.AddSDLMapping(platform: ClientPlatformType, mapping: cstring) -> success: bool
```
Flags: restricted, secret args only when untainted

#### C_GamePad.ApplyConfigs
```lua
C_GamePad.ApplyConfigs()
```
Flags: restricted

#### C_GamePad.AxisIndexToConfigName
```lua
C_GamePad.AxisIndexToConfigName(axisIndex: number) -> configName: cstring?
```
Flags: secret args only when untainted

#### C_GamePad.ButtonBindingToIndex
```lua
C_GamePad.ButtonBindingToIndex(bindingName: cstring) -> buttonIndex: number?
```
Flags: secret args only when untainted

#### C_GamePad.ButtonIndexToBinding
```lua
C_GamePad.ButtonIndexToBinding(buttonIndex: number) -> bindingName: cstring?
```
Flags: secret args only when untainted

#### C_GamePad.ButtonIndexToConfigName
```lua
C_GamePad.ButtonIndexToConfigName(buttonIndex: number) -> configName: cstring?
```
Flags: secret args only when untainted

#### C_GamePad.ClearLedColor
```lua
C_GamePad.ClearLedColor()
```

#### C_GamePad.DeleteConfig
```lua
C_GamePad.DeleteConfig(configID: GamePadConfigID)
```
Flags: restricted, secret args only when untainted

#### C_GamePad.GetActiveDeviceID
```lua
C_GamePad.GetActiveDeviceID() -> deviceID: number
```

#### C_GamePad.GetAllConfigIDs
```lua
C_GamePad.GetAllConfigIDs() -> configIDs: GamePadConfigID[]
```

#### C_GamePad.GetAllDeviceIDs
```lua
C_GamePad.GetAllDeviceIDs() -> deviceIDs: number[]
```

#### C_GamePad.GetAllowHoverEventsWithFreeLook
```lua
C_GamePad.GetAllowHoverEventsWithFreeLook() -> enabled: bool
```

#### C_GamePad.GetCombinedDeviceID
```lua
C_GamePad.GetCombinedDeviceID() -> deviceID: number
```

#### C_GamePad.GetConfig
```lua
C_GamePad.GetConfig(configID: GamePadConfigID) -> config: GamePadConfig?
```
Flags: secret args only when untainted

#### C_GamePad.GetDeviceMappedState
```lua
C_GamePad.GetDeviceMappedState(deviceID: number?) -> state: GamePadMappedState?
```
Flags: secret args only when untainted

#### C_GamePad.GetDeviceRawState
```lua
C_GamePad.GetDeviceRawState(deviceID: number) -> rawState: GamePadRawState?
```
Flags: secret args only when untainted

#### C_GamePad.GetLedColor
```lua
C_GamePad.GetLedColor() -> color: ColorMixin
```

#### C_GamePad.GetPowerLevel
```lua
C_GamePad.GetPowerLevel(deviceID: number?) -> powerLevel: GamePadPowerLevel
```
Flags: secret args only when untainted

#### C_GamePad.IsEnabled
```lua
C_GamePad.IsEnabled() -> enabled: bool
```

#### C_GamePad.SetAllowHoverEventsWithFreeLook
```lua
C_GamePad.SetAllowHoverEventsWithFreeLook(enable: bool)
```
Flags: secret args only when untainted

#### C_GamePad.SetConfig
```lua
C_GamePad.SetConfig(config: GamePadConfig)
```
Flags: restricted, secret args only when untainted

#### C_GamePad.SetLedColor
```lua
C_GamePad.SetLedColor(color: ColorMixin)
```
Flags: secret args only when untainted

#### C_GamePad.SetVibration
```lua
C_GamePad.SetVibration(vibrationType: cstring, intensity: number)
```
Flags: secret args only when untainted

#### C_GamePad.StickIndexToConfigName
```lua
C_GamePad.StickIndexToConfigName(stickIndex: number) -> configName: cstring?
```
Flags: secret args only when untainted

#### C_GamePad.StopVibration
```lua
C_GamePad.StopVibration()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `GAME_PAD_ACTIVE_CHANGED` | isActive | ✅ | ✅ |  |
| `GAME_PAD_ALLOW_HOVER_EVENTS_WITH_FREE_LOOK_CHANGED` | enabled | ✅ | ✅ |  |
| `GAME_PAD_CONFIGS_CHANGED` |  | ✅ | ✅ |  |
| `GAME_PAD_CONNECTED` |  | ✅ | ✅ |  |
| `GAME_PAD_DISCONNECTED` |  | ✅ | ✅ |  |
| `GAME_PAD_POWER_CHANGED` | powerLevel | ✅ | ✅ |  |

## Tables (enums and structures)

### GamePadAxisConfig (Structure)
| Field | Type | Notes |
|---|---|---|
| `axis` | string |  |
| `shift` | number? |  |
| `scale` | number? |  |
| `deadzone` | number? |  |
| `buttonThreshold` | number? |  |
| `buttonPos` | string? |  |
| `buttonNeg` | string? |  |
| `comment` | string? |  |

### GamePadConfig (Structure)
| Field | Type | Notes |
|---|---|---|
| `comment` | string? |  |
| `name` | string? |  |
| `configID` | GamePadConfigID |  |
| `labelStyle` | string? |  |
| `rawButtonMappings` | GamePadRawButtonMapping[] |  |
| `rawAxisMappings` | GamePadRawAxisMapping[] |  |
| `axisConfigs` | GamePadAxisConfig[] |  |
| `stickConfigs` | GamePadStickConfig[] |  |

### GamePadConfigID (Structure)
| Field | Type | Notes |
|---|---|---|
| `vendorID` | number? |  |
| `productID` | number? |  |

### GamePadMappedState (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `labelStyle` | string |  |
| `buttonCount` | number |  |
| `axisCount` | number |  |
| `stickCount` | number |  |
| `buttons` | bool[] |  |
| `axes` | number[] |  |
| `sticks` | GamePadStick[] |  |

### GamePadRawAxisMapping (Structure)
| Field | Type | Notes |
|---|---|---|
| `rawIndex` | number |  |
| `axis` | string? |  |
| `comment` | string? |  |

### GamePadRawButtonMapping (Structure)
| Field | Type | Notes |
|---|---|---|
| `rawIndex` | number |  |
| `button` | string? |  |
| `axis` | string? |  |
| `axisValue` | number? |  |
| `comment` | string? |  |

### GamePadRawState (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `vendorID` | number |  |
| `productID` | number |  |
| `rawButtonCount` | number |  |
| `rawAxisCount` | number |  |
| `rawButtons` | bool[] |  |
| `rawAxes` | number[] |  |

### GamePadStick (Structure)
| Field | Type | Notes |
|---|---|---|
| `x` | number |  |
| `y` | number |  |
| `len` | number |  |

### GamePadStickConfig (Structure)
| Field | Type | Notes |
|---|---|---|
| `stick` | string |  |
| `axisX` | string? |  |
| `axisY` | string? |  |
| `deadzone` | number? |  |
| `deadzoneX` | number? |  |
| `deadzoneY` | number? |  |
| `comment` | string? |  |

