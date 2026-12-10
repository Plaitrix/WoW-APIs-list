# CovenantCallings (`C_CovenantCallings`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_CovenantCallings.AreCallingsUnlocked()` | unlocked | ✅ | ✅ |  |
| `C_CovenantCallings.RequestCallings()` |  | ✅ | ✅ |  |

### Signatures

#### C_CovenantCallings.AreCallingsUnlocked
```lua
C_CovenantCallings.AreCallingsUnlocked() -> unlocked: bool
```

#### C_CovenantCallings.RequestCallings
```lua
C_CovenantCallings.RequestCallings()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `COVENANT_CALLINGS_UPDATED` | callings | ✅ | ✅ |  |

