# LimitedInput (`C_LimitedInput`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_LimitedInput.LimitedInputAllowed(type)` | allowed |  |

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

