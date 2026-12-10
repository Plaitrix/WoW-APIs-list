# BlizzCon2026Scripts (`C_BlizzCon2026`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_BlizzCon2026.GetExperience()` | experience | ✅ | ✅ |  |
| `C_BlizzCon2026.IsActive()` | isActive | ✅ | ✅ |  |
| `C_BlizzCon2026.IsColdSwapFeatureEnabled()` | isEnabled | ✅ | ✅ |  |
| `C_BlizzCon2026.SetExperience(experience)` |  | ✅ | ✅ |  |

### Signatures

#### C_BlizzCon2026.GetExperience
```lua
C_BlizzCon2026.GetExperience() -> experience: Bc26Experience
```

#### C_BlizzCon2026.IsActive
```lua
C_BlizzCon2026.IsActive() -> isActive: bool
```

#### C_BlizzCon2026.IsColdSwapFeatureEnabled
```lua
C_BlizzCon2026.IsColdSwapFeatureEnabled() -> isEnabled: bool
```

#### C_BlizzCon2026.SetExperience
```lua
C_BlizzCon2026.SetExperience(experience: Bc26Experience)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `BC_26_COLD_SWAP_FEATURE_ENABLED_CHANGED` | newEnabled, oldEnabled | ✅ | ✅ | unique |
| `BC_26_EXPERIENCE_CHANGED` | newExperience, oldExperience | ✅ | ✅ | unique |

## Tables (enums and structures)

### Bc26Experience (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Skyborne` | Bc26Experience | = 0 |
| `Dungeon` | Bc26Experience | = 1 |

