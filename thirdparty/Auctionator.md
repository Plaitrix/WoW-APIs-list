# Auctionator (Auctionator.API.v1)

Auctionator exposes `Auctionator.API.v1`. Every call takes a **callerID** first: your addon's name, as a string. List `Auctionator` under `## OptionalDeps` in your TOC.

| Function | Status |
|---|---|
| `Auctionator.API.v1.GetAuctionPriceByItemLink(callerID, itemLink) -> copper?` | ✅ works in Forever (used by a live addon) |
| `Auctionator.API.v1.GetAuctionPriceByItemID(callerID, itemID) -> copper?` | ❔ unverified |
| `Auctionator.API.v1.GetVendorPriceByItemLink(callerID, itemLink) -> copper?` | ❔ unverified |
| `Auctionator.API.v1.GetVendorPriceByItemID(callerID, itemID) -> copper?` | ❔ unverified |
| `Auctionator.API.v1.GetAuctionAgeByItemLink(callerID, itemLink) -> days?` | ❔ unverified |
| `Auctionator.API.v1.IsAuctionDataExactByItemLink(callerID, itemLink) -> bool` | ❔ unverified |
| `Auctionator.API.v1.RegisterForDBUpdate(callerID, callback)` | ❔ unverified |
| `Auctionator.API.v1.MultiSearch(callerID, searchTerms)` | ❔ unverified |
| `Auctionator.API.v1.MultiSearchExact(callerID, searchTerms)` | ❔ unverified |

```lua
local function AuctionatorPrice(itemLink)
  local api = Auctionator and Auctionator.API and Auctionator.API.v1
  return api and itemLink and api.GetAuctionPriceByItemLink("MyAddon", itemLink)
end
```

Unverified rows are from memory of Auctionator's public API and need checking against `Interface/AddOns/Auctionator/Source/API/v1/` in an installed copy. Please fix this table by PR if you check them.
