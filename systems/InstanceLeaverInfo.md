# InstanceLeaverInfo (`C_InstanceLeaver`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_InstanceLeaver.IsPlayerLeaver()` | isLeaver |  |

### Signatures

#### C_InstanceLeaver.IsPlayerLeaver
> Returns whether the player is considered a leaver for repeatedly abandoning mythic+ groups.
```lua
C_InstanceLeaver.IsPlayerLeaver() -> isLeaver: bool
```

## Events

| Event | Payload | Notes |
|---|---|---|
| `INSTANCE_LEAVER_STATUS_CHANGED` | isLeaver |  |

