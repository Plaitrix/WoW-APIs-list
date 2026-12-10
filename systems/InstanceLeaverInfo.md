# InstanceLeaverInfo (`C_InstanceLeaver`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_InstanceLeaver.IsPlayerLeaver()` | isLeaver | ✅ | ✅ |  |

### Signatures

#### C_InstanceLeaver.IsPlayerLeaver
> Returns whether the player is considered a leaver for repeatedly abandoning mythic+ groups.
```lua
C_InstanceLeaver.IsPlayerLeaver() -> isLeaver: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `INSTANCE_LEAVER_STATUS_CHANGED` | isLeaver | ✅ | ✅ |  |

