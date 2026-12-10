# BlizzCon2026Scripts (`C_BlizzCon2026`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_BlizzCon2026.GetExperience()` | experience |  |
| `C_BlizzCon2026.IsActive()` | isActive |  |
| `C_BlizzCon2026.IsColdSwapFeatureEnabled()` | isEnabled |  |
| `C_BlizzCon2026.SetExperience(experience)` |  |  |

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

| Event | Payload | Notes |
|---|---|---|
| `BC_26_COLD_SWAP_FEATURE_ENABLED_CHANGED` | newEnabled, oldEnabled | unique |
| `BC_26_EXPERIENCE_CHANGED` | newExperience, oldExperience | unique |

## Tables (enums and structures)

### Bc26Experience (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Skyborne` | Bc26Experience | = 0 |
| `Dungeon` | Bc26Experience | = 1 |

