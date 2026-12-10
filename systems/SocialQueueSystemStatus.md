# SocialQueueSystemStatus (`C_SocialQueue`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_SocialQueue.IsSystemEnabled()` | isSystemEnabled | ✅ | ✅ |  |
| `C_SocialQueue.IsSystemSupported()` | isSystemSupported | ✅ | ✅ |  |

### Signatures

#### C_SocialQueue.IsSystemEnabled
```lua
C_SocialQueue.IsSystemEnabled() -> isSystemEnabled: bool
```

#### C_SocialQueue.IsSystemSupported
```lua
C_SocialQueue.IsSystemSupported() -> isSystemSupported: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `SOCIAL_UI_SOCIAL_QUEUE_SYSTEM_STATUS_UPDATED` |  | ✅ | ✅ |  |

