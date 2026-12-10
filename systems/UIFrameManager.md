# UIFrameManager (`C_FrameManager`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_FrameManager.GetFrameVisibilityState(frameType)` | shouldShow |  |

### Signatures

#### C_FrameManager.GetFrameVisibilityState
```lua
C_FrameManager.GetFrameVisibilityState(frameType: UIFrameType) -> shouldShow: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `FRAME_MANAGER_UPDATE_ALL` |  |  |
| `FRAME_MANAGER_UPDATE_FRAME` | type, show |  |

## Tables (enums and structures)

### UIFrameType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `JailersTowerBuffs` | UIFrameType | = 0 |
| `InterruptTutorial` | UIFrameType | = 1 |

