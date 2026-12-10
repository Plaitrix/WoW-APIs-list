# MailInfo (`C_Mail`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Mail.CanCheckInbox()` | canCheckInbox, secondsUntilAllowed | ✅ | ✅ |  |
| `C_Mail.GetCraftingOrderMailInfo(inboxIndex)` | info | ✅ | ✅ |  |
| `C_Mail.HasInboxMoney(inboxIndex)` | inboxItemHasMoneyAttached | ✅ | ✅ |  |
| `C_Mail.IsCODEnabled()` | isCODEnabled | ✅ | ✅ |  |
| `C_Mail.IsCommandPending()` | isCommandPending | ✅ | ✅ |  |
| `C_Mail.SetOpeningAll(openingAll)` |  | ✅ | ✅ |  |

### Signatures

#### C_Mail.CanCheckInbox
```lua
C_Mail.CanCheckInbox() -> canCheckInbox: bool, secondsUntilAllowed: number
```

#### C_Mail.GetCraftingOrderMailInfo
```lua
C_Mail.GetCraftingOrderMailInfo(inboxIndex: luaIndex) -> info: CraftingOrderMailInfo?
```
Flags: secret args only when untainted

#### C_Mail.HasInboxMoney
```lua
C_Mail.HasInboxMoney(inboxIndex: luaIndex) -> inboxItemHasMoneyAttached: bool
```
Flags: secret args only when untainted

#### C_Mail.IsCODEnabled
```lua
C_Mail.IsCODEnabled() -> isCODEnabled: bool
```

#### C_Mail.IsCommandPending
```lua
C_Mail.IsCommandPending() -> isCommandPending: bool
```

#### C_Mail.SetOpeningAll
```lua
C_Mail.SetOpeningAll(openingAll: bool)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `CLOSE_INBOX_ITEM` | mailIndex | ✅ | ✅ |  |
| `MAIL_CLOSED` |  | ✅ | ✅ |  |
| `MAIL_FAILED` | itemID | ✅ | ✅ |  |
| `MAIL_INBOX_UPDATE` |  | ✅ | ✅ | unique |
| `MAIL_LOCK_SEND_ITEMS` | attachSlot, itemLink | ✅ | ✅ |  |
| `MAIL_OPEN_ALL_CANCELED` |  | ✅ | ✅ |  |
| `MAIL_SEND_INFO_UPDATE` |  | ✅ | ✅ | unique |
| `MAIL_SEND_SUCCESS` |  | ✅ | ✅ |  |
| `MAIL_SHOW` |  | ✅ | ✅ |  |
| `MAIL_SUCCESS` | itemID | ✅ | ✅ |  |
| `MAIL_UNLOCK_SEND_ITEMS` |  | ✅ | ✅ |  |
| `SEND_MAIL_COD_CHANGED` |  | ✅ | ✅ |  |
| `SEND_MAIL_MONEY_CHANGED` |  | ✅ | ✅ |  |
| `UPDATE_PENDING_MAIL` |  | ✅ | ✅ |  |

