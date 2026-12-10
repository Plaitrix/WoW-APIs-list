# UIFrameManager (`C_FrameManager`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_FrameManager.GetFrameVisibilityState(frameType)` | shouldShow | ✅ | ✅ |  |

### Signatures

#### C_FrameManager.GetFrameVisibilityState
```lua
C_FrameManager.GetFrameVisibilityState(frameType: UIFrameType) -> shouldShow: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `FRAME_MANAGER_UPDATE_ALL` |  | ✅ | ✅ |  |
| `FRAME_MANAGER_UPDATE_FRAME` | type, show | ✅ | ✅ |  |

## Tables (enums and structures)

### UIFrameType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `JailersTowerBuffs` | UIFrameType | = 0 |
| `InterruptTutorial` | UIFrameType | = 1 |

