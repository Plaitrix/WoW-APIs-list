# MailInfo (`C_Mail`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes
- **Forever full check (2026-12-10):** 6 functions, 14 events. Identical to Retail.

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_Mail.CanCheckInbox()` | canCheckInbox, secondsUntilAllowed |  |
| `C_Mail.GetCraftingOrderMailInfo(inboxIndex)` | info |  |
| `C_Mail.HasInboxMoney(inboxIndex)` | inboxItemHasMoneyAttached |  |
| `C_Mail.IsCODEnabled()` | isCODEnabled |  |
| `C_Mail.IsCommandPending()` | isCommandPending |  |
| `C_Mail.SetOpeningAll(openingAll)` |  |  |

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

| Event | Payload | Notes |
|---|---|---|
| `CLOSE_INBOX_ITEM` | mailIndex |  |
| `MAIL_CLOSED` |  |  |
| `MAIL_FAILED` | itemID |  |
| `MAIL_INBOX_UPDATE` |  | unique |
| `MAIL_LOCK_SEND_ITEMS` | attachSlot, itemLink |  |
| `MAIL_OPEN_ALL_CANCELED` |  |  |
| `MAIL_SEND_INFO_UPDATE` |  | unique |
| `MAIL_SEND_SUCCESS` |  |  |
| `MAIL_SHOW` |  |  |
| `MAIL_SUCCESS` | itemID |  |
| `MAIL_UNLOCK_SEND_ITEMS` |  |  |
| `SEND_MAIL_COD_CHANGED` |  |  |
| `SEND_MAIL_MONEY_CHANGED` |  |  |
| `UPDATE_PENDING_MAIL` |  |  |

