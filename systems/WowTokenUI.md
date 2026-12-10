# WowTokenUI (`C_WowTokenUI`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_WowTokenUI.ShouldDisplayInAuctionHouse()` | displayInAH | ✅ | ✅ |  |
| `C_WowTokenUI.StartTokenSell(tokenGUID)` |  | ✅ | ✅ |  |

### Signatures

#### C_WowTokenUI.ShouldDisplayInAuctionHouse
```lua
C_WowTokenUI.ShouldDisplayInAuctionHouse() -> displayInAH: bool
```

#### C_WowTokenUI.StartTokenSell
```lua
C_WowTokenUI.StartTokenSell(tokenGUID: WOWGUID)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `TOKEN_AUCTION_SOLD` |  | ✅ | ✅ |  |
| `TOKEN_BUY_CONFIRM_REQUIRED` |  | ✅ | ✅ |  |
| `TOKEN_BUY_RESULT` | result | ✅ | ✅ |  |
| `TOKEN_CAN_VETERAN_BUY_UPDATE` | result | ✅ | ✅ |  |
| `TOKEN_DISTRIBUTIONS_UPDATED` | result | ✅ | ✅ |  |
| `TOKEN_MARKET_PRICE_UPDATED` | result | ✅ | ✅ |  |
| `TOKEN_REDEEM_BALANCE_UPDATED` |  | ✅ | ✅ |  |
| `TOKEN_REDEEM_CONFIRM_REQUIRED` | choiceType | ✅ | ✅ |  |
| `TOKEN_REDEEM_FRAME_SHOW` |  | ✅ | ✅ |  |
| `TOKEN_REDEEM_GAME_TIME_UPDATED` |  | ✅ | ✅ |  |
| `TOKEN_REDEEM_RESULT` | result, choiceType | ✅ | ✅ |  |
| `TOKEN_SELL_CONFIRMED` |  | ✅ | ✅ |  |
| `TOKEN_SELL_CONFIRM_REQUIRED` |  | ✅ | ✅ |  |
| `TOKEN_SELL_RESULT` | result | ✅ | ✅ |  |
| `TOKEN_STATUS_CHANGED` |  | ✅ | ✅ |  |

