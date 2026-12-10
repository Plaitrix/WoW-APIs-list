# BlackMarketInfo (`C_BlackMarketInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `BLACK_MARKET_BID_RESULT` | marketID, resultCode | ✅ | ✅ |  |
| `BLACK_MARKET_CLOSE` |  | ✅ | ✅ |  |
| `BLACK_MARKET_ITEM_UPDATE` |  | ✅ | ✅ |  |
| `BLACK_MARKET_OPEN` |  | ✅ | ✅ |  |
| `BLACK_MARKET_OUTBID` | marketID, itemID | ✅ | ✅ |  |
| `BLACK_MARKET_UNAVAILABLE` |  | ✅ | ✅ |  |
| `BLACK_MARKET_WON` | marketID, itemID | ✅ | ✅ |  |

