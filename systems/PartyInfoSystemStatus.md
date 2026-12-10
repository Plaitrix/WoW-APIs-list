# PartyInfoSystemStatus (`C_PartyInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_PartyInfo.IsRaidListEnabled()` | isRaidListEnabled | ✅ | ✅ |  |
| `C_PartyInfo.IsRaidListSupported()` | isRaidListSupported | ✅ | ✅ |  |

### Signatures

#### C_PartyInfo.IsRaidListEnabled
```lua
C_PartyInfo.IsRaidListEnabled() -> isRaidListEnabled: bool
```

#### C_PartyInfo.IsRaidListSupported
```lua
C_PartyInfo.IsRaidListSupported() -> isRaidListSupported: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `SOCIAL_UI_RAID_LIST_SYSTEM_STATUS_UPDATED` |  | ✅ | ✅ |  |

