# ImmersiveInteraction (`C_ImmersiveInteraction`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ImmersiveInteraction.HasImmersiveInteraction()` | immersiveInteraction | ✅ | ✅ |  |

### Signatures

#### C_ImmersiveInteraction.HasImmersiveInteraction
```lua
C_ImmersiveInteraction.HasImmersiveInteraction() -> immersiveInteraction: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `IMMERSIVE_INTERACTION_BEGIN` |  | ✅ | ✅ |  |
| `IMMERSIVE_INTERACTION_END` |  | ✅ | ✅ |  |

