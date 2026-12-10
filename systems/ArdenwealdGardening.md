# ArdenwealdGardening (`C_ArdenwealdGardening`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ArdenwealdGardening.GetGardenData()` | data | ✅ | ✅ |  |
| `C_ArdenwealdGardening.IsGardenAccessible()` | accessible | ✅ | ✅ |  |

### Signatures

#### C_ArdenwealdGardening.GetGardenData
```lua
C_ArdenwealdGardening.GetGardenData() -> data: ArdenwealdGardenData
```

#### C_ArdenwealdGardening.IsGardenAccessible
```lua
C_ArdenwealdGardening.IsGardenAccessible() -> accessible: bool
```

## Tables (enums and structures)

### ArdenwealdGardenData (Structure)
| Field | Type | Notes |
|---|---|---|
| `active` | number |  |
| `ready` | number |  |
| `remainingSeconds` | time_t |  |

