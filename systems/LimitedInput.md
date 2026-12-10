# LimitedInput (`C_LimitedInput`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_LimitedInput.LimitedInputAllowed(type)` | allowed | ✅ | ✅ |  |

### Signatures

#### C_LimitedInput.LimitedInputAllowed
```lua
C_LimitedInput.LimitedInputAllowed(type: LimitedInputType) -> allowed: bool
```
Flags: secret args only when untainted

## Tables (enums and structures)

### LimitedInputType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `MouseMove` | LimitedInputType | = 0 |
| `MouseDown` | LimitedInputType | = 1 |
| `MouseUp` | LimitedInputType | = 2 |
| `MouseWheel` | LimitedInputType | = 3 |

