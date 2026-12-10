# TradeSkillMaster (TSM_API)

TSM exposes a public `TSM_API` global. Check `TSM_API` exists before calling (`if TSM_API then ... end`), and list `TradeSkillMaster` under `## OptionalDeps` in your TOC.

| Function | Status |
|---|---|
| `TSM_API.ToItemString(itemLinkOrString) -> itemString` | ✅ works in Forever (used by a live addon) |
| `TSM_API.GetCustomPriceValue(priceString, itemString) -> copper?` | ✅ works in Forever (used by a live addon) |

```lua
local function TSMPrice(itemLink, source)          -- source e.g. "dbmarket", "dbminbuyout", "dbregionmarketavg"
  if not (TSM_API and itemLink) then return nil end
  local itemString = TSM_API.ToItemString(itemLink)
  return itemString and TSM_API.GetCustomPriceValue(source or "dbmarket", itemString)
end
```

The full, authoritative list of functions is in the TSM addon itself: `Interface/AddOns/TradeSkillMaster/External/TSM_API.lua` (path may differ by TSM version). PRs that add more functions from that file are welcome.
