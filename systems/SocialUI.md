# SocialUI (`C_SocialUI`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_SocialUI.IsSystemEnabled()` | isSocialUISystemEnabled | ✅ | ✅ |  |

### Signatures

#### C_SocialUI.IsSystemEnabled
```lua
C_SocialUI.IsSystemEnabled() -> isSocialUISystemEnabled: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `SOCIAL_UI_SYSTEM_STATUS_UPDATED` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### SocialSystemType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Friends` | SocialSystemType | = 0 |
| `QuickJoin` | SocialSystemType | = 1 |
| `RaidList` | SocialSystemType | = 2 |
| `RecruitAFriend` | SocialSystemType | = 3 |
| `RecentAllies` | SocialSystemType | = 4 |

### SocialUIBlockType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | SocialUIBlockType | = 0 |
| `Ignore` | SocialUIBlockType | = 1 |
| `BattleNetInviteBlock` | SocialUIBlockType | = 2 |

### SocialUIPresenceType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Unknown` | SocialUIPresenceType | = 0 |
| `Online` | SocialUIPresenceType | = 1 |
| `Offline` | SocialUIPresenceType | = 2 |
| `Away` | SocialUIPresenceType | = 3 |
| `Busy` | SocialUIPresenceType | = 4 |
| `AppearOffline` | SocialUIPresenceType | = 5 |

