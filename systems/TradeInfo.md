# TradeInfo (`C_TradeInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_TradeInfo.AddTradeMoney()` |  | ✅ | ✅ | restricted |
| `C_TradeInfo.PickupTradeMoney(amount)` |  | ✅ | ✅ | restricted |
| `C_TradeInfo.SetTradeMoney(amount)` |  | ✅ | ✅ | restricted |
| `C_TradeInfo.ShouldShowTradeOfferWarning()` | shouldShow | ✅ | ✅ |  |

### Signatures

#### C_TradeInfo.AddTradeMoney
> Adds any cursor-held money to the current trade offer.
```lua
C_TradeInfo.AddTradeMoney()
```
Flags: restricted

#### C_TradeInfo.PickupTradeMoney
```lua
C_TradeInfo.PickupTradeMoney(amount: WOWMONEY)
```
Flags: restricted, secret args only when untainted

#### C_TradeInfo.SetTradeMoney
> Sets the amount of money in the current trade offer.
```lua
C_TradeInfo.SetTradeMoney(amount: WOWMONEY)
```
Flags: restricted, secret args only when untainted

#### C_TradeInfo.ShouldShowTradeOfferWarning
```lua
C_TradeInfo.ShouldShowTradeOfferWarning() -> shouldShow: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `PLAYER_TRADE_CURRENCY` |  | ✅ | ✅ |  |
| `PLAYER_TRADE_MONEY` |  | ✅ | ✅ |  |
| `TRADE_ACCEPT_UPDATE` | playerAccepted, targetAccepted | ✅ | ✅ |  |
| `TRADE_CLOSED` |  | ✅ | ✅ |  |
| `TRADE_CURRENCY_CHANGED` |  | ✅ | ✅ |  |
| `TRADE_MONEY_CHANGED` |  | ✅ | ✅ |  |
| `TRADE_PLAYER_ITEM_CHANGED` | tradeSlotIndex | ✅ | ✅ |  |
| `TRADE_POTENTIAL_BIND_ENCHANT` | canBecomeBoundForTrade | ✅ | ✅ |  |
| `TRADE_POTENTIAL_REMOVE_TRANSMOG` | itemLink, tradeSlotIndex | ✅ | ✅ |  |
| `TRADE_REQUEST` | name | ✅ | ✅ |  |
| `TRADE_REQUEST_CANCEL` |  | ✅ | ✅ |  |
| `TRADE_SHOW` |  | ✅ | ✅ |  |
| `TRADE_TARGET_ITEM_CHANGED` | tradeSlotIndex | ✅ | ✅ |  |
| `TRADE_UPDATE` |  | ✅ | ✅ |  |
| `TRADE_UPDATE_WARNINGS` |  | ✅ | ✅ |  |

