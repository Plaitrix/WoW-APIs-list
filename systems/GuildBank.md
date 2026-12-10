# GuildBank (`C_GuildBank`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_GuildBank.IsGuildBankEnabled()` | enabled | ✅ | ✅ |  |

### Signatures

#### C_GuildBank.IsGuildBankEnabled
```lua
C_GuildBank.IsGuildBankEnabled() -> enabled: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `GUILDBANKBAGSLOTS_CHANGED` |  | ✅ | ✅ |  |
| `GUILDBANKFRAME_CLOSED` |  | ✅ | ✅ |  |
| `GUILDBANKFRAME_OPENED` |  | ✅ | ✅ |  |
| `GUILDBANKLOG_UPDATE` |  | ✅ | ✅ |  |
| `GUILDBANK_ITEM_LOCK_CHANGED` |  | ✅ | ✅ |  |
| `GUILDBANK_TEXT_CHANGED` | guildBankTab | ✅ | ✅ |  |
| `GUILDBANK_UPDATE_MONEY` |  | ✅ | ✅ |  |
| `GUILDBANK_UPDATE_TABS` |  | ✅ | ✅ |  |
| `GUILDBANK_UPDATE_TEXT` | guildBankTab | ✅ | ✅ |  |
| `GUILDBANK_UPDATE_WITHDRAWMONEY` |  | ✅ | ✅ |  |

