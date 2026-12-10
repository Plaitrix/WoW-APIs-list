# PingManagerSecure (`C_PingSecure`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail
- **Environment:** SecureOnly

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_PingSecure.ClearHitTestPingInfo()` |  | ✅ | ✅ | restricted |
| `C_PingSecure.CreateFrame()` |  | ✅ | ✅ | restricted |
| `C_PingSecure.DisplayError(error)` |  | ✅ | ✅ | restricted |
| `C_PingSecure.GetTargetPingReceiver(mousePosX, mousePosY)` | frame | ✅ | ✅ | restricted |
| `C_PingSecure.SendHitTestPing([type])` | result | ✅ | ✅ | restricted |
| `C_PingSecure.SendPlayerItemPing(itemID)` | result | ✅ | ✅ | restricted |
| `C_PingSecure.SendPlayerSpellCategoryPing(spellCategoryID)` | result | ✅ | ✅ | restricted |
| `C_PingSecure.SendPlayerSpellPing(spellID)` | result | ✅ | ✅ | restricted |
| `C_PingSecure.SendUnitPing(target, [type], [isPlayerResource])` | result | ✅ | ✅ | restricted |
| `C_PingSecure.SetHitTestPingTarget(mousePosX, mousePosY, [forcePointPing])` | state | ✅ | ✅ | restricted |
| `C_PingSecure.SetHitTestTargetAndSendPing()` | result | ✅ | ✅ | restricted |
| `C_PingSecure.SetPendingPingOffScreenCallback(cb)` |  | ✅ | ✅ | restricted |
| `C_PingSecure.SetPingCooldownStartedCallback(cb)` |  | ✅ | ✅ | restricted |
| `C_PingSecure.SetPingPinFrameAddedCallback(cb)` |  | ✅ | ✅ | restricted |
| `C_PingSecure.SetPingPinFrameRemovedCallback(cb)` |  | ✅ | ✅ | restricted |
| `C_PingSecure.SetPingPinFrameScreenClampStateUpdatedCallback(cb)` |  | ✅ | ✅ | restricted |
| `C_PingSecure.SetPingRadialWheelCreatedCallback(cb)` |  | ✅ | ✅ | restricted |
| `C_PingSecure.SetSendMacroPingCallback(cb)` |  | ✅ | ✅ | restricted |
| `C_PingSecure.SetTogglePingListenerCallback(cb)` |  | ✅ | ✅ | restricted |

### Signatures

#### C_PingSecure.ClearHitTestPingInfo
```lua
C_PingSecure.ClearHitTestPingInfo()
```
Flags: restricted

#### C_PingSecure.CreateFrame
```lua
C_PingSecure.CreateFrame()
```
Flags: restricted

#### C_PingSecure.DisplayError
```lua
C_PingSecure.DisplayError(error: cstring)
```
Flags: restricted, secret args only when untainted

#### C_PingSecure.GetTargetPingReceiver
```lua
C_PingSecure.GetTargetPingReceiver(mousePosX: number, mousePosY: number) -> frame: ScriptRegion
```
Flags: restricted, secret args only when untainted

#### C_PingSecure.SendHitTestPing
```lua
C_PingSecure.SendHitTestPing(type: PingSubjectType?) -> result: SendPingResult
```
Flags: restricted, secret args only when untainted

#### C_PingSecure.SendPlayerItemPing
```lua
C_PingSecure.SendPlayerItemPing(itemID: number) -> result: SendPingResult
```
Flags: restricted, secret args only when untainted

#### C_PingSecure.SendPlayerSpellCategoryPing
```lua
C_PingSecure.SendPlayerSpellCategoryPing(spellCategoryID: number) -> result: SendPingResult
```
Flags: restricted, secret args only when untainted

#### C_PingSecure.SendPlayerSpellPing
```lua
C_PingSecure.SendPlayerSpellPing(spellID: number) -> result: SendPingResult
```
Flags: restricted, secret args only when untainted

#### C_PingSecure.SendUnitPing
```lua
C_PingSecure.SendUnitPing(target: WOWGUID, type: PingSubjectType?, isPlayerResource: bool?) -> result: SendPingResult
```
Flags: restricted, secret args only when untainted

#### C_PingSecure.SetHitTestPingTarget
```lua
C_PingSecure.SetHitTestPingTarget(mousePosX: number, mousePosY: number, forcePointPing: bool?) -> state: PingSetTargetState
```
Flags: restricted, secret args only when untainted

#### C_PingSecure.SetHitTestTargetAndSendPing
```lua
C_PingSecure.SetHitTestTargetAndSendPing() -> result: SendPingResult
```
Flags: restricted

#### C_PingSecure.SetPendingPingOffScreenCallback
```lua
C_PingSecure.SetPendingPingOffScreenCallback(cb: PendingPingOffScreenCallback)
```
Flags: restricted, secret args only when untainted

#### C_PingSecure.SetPingCooldownStartedCallback
```lua
C_PingSecure.SetPingCooldownStartedCallback(cb: PingCooldownStartedCallback)
```
Flags: restricted, secret args only when untainted

#### C_PingSecure.SetPingPinFrameAddedCallback
```lua
C_PingSecure.SetPingPinFrameAddedCallback(cb: PingPinFrameAddedCallback)
```
Flags: restricted, secret args only when untainted

#### C_PingSecure.SetPingPinFrameRemovedCallback
```lua
C_PingSecure.SetPingPinFrameRemovedCallback(cb: PingPinFrameRemovedCallback)
```
Flags: restricted, secret args only when untainted

#### C_PingSecure.SetPingPinFrameScreenClampStateUpdatedCallback
```lua
C_PingSecure.SetPingPinFrameScreenClampStateUpdatedCallback(cb: PingPinFrameScreenClampStateUpdatedCallback)
```
Flags: restricted, secret args only when untainted

#### C_PingSecure.SetPingRadialWheelCreatedCallback
```lua
C_PingSecure.SetPingRadialWheelCreatedCallback(cb: PingRadialWheelCreatedCallback)
```
Flags: restricted, secret args only when untainted

#### C_PingSecure.SetSendMacroPingCallback
```lua
C_PingSecure.SetSendMacroPingCallback(cb: SendMacroPingCallback)
```
Flags: restricted, secret args only when untainted

#### C_PingSecure.SetTogglePingListenerCallback
```lua
C_PingSecure.SetTogglePingListenerCallback(cb: TogglePingListenerCallback)
```
Flags: restricted, secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `UNIT_PING_PIN_ADDED` | guid, uiTextureKit | ✅ | ✅ | restricted |
| `UNIT_PING_PIN_REMOVED` | guid | ✅ | ✅ | restricted |

## Tables (enums and structures)

### PendingPingOffScreenCallback (CallbackType)

### PingActionCooldownUIInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `durationMs` | number | default 0 |
| `remainingMs` | number | default 0 |

### PingActionUIInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `spellID` | number | default 0 |
| `itemID` | number | default 0 |
| `textureFileDataID` | number | default 0 |
| `cooldownInfo` | PingActionCooldownUIInfo? |  |
| `spellCategoryID` | number | default 0 |

### PingCooldownStartedCallback (CallbackType)

### PingPinFrameAddedCallback (CallbackType)

### PingPinFrameRemovedCallback (CallbackType)

### PingPinFrameScreenClampStateUpdatedCallback (CallbackType)

### PingRadialWheelCreatedCallback (CallbackType)

### SendMacroPingCallback (CallbackType)

### SendPingResult (Structure)
| Field | Type | Notes |
|---|---|---|
| `type` | PingSubjectType? |  |
| `result` | PingResult |  |

### TogglePingListenerCallback (CallbackType)

