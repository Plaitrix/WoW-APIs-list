# AuctionHouse (`C_AuctionHouse`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_AuctionHouse.CalculateCommodityDeposit(itemID, duration, quantity)` | depositCost | ✅ | ✅ |  |
| `C_AuctionHouse.CalculateItemDeposit(item, duration, quantity)` | depositCost | ✅ | ✅ |  |
| `C_AuctionHouse.CanCancelAuction(ownedAuctionID)` | canCancelAuction | ✅ | ✅ |  |
| `C_AuctionHouse.CancelAuction(ownedAuctionID)` |  | ✅ | ✅ | restricted |
| `C_AuctionHouse.CancelCommoditiesPurchase()` |  | ✅ | ✅ |  |
| `C_AuctionHouse.CancelSell()` |  | ✅ | ✅ |  |
| `C_AuctionHouse.CloseAuctionHouse()` |  | ✅ | ✅ |  |
| `C_AuctionHouse.ConfirmCommoditiesPurchase(itemID, quantity)` |  | ✅ | ✅ |  |
| `C_AuctionHouse.ConfirmPostCommodity(item, duration, quantity, unitPrice)` |  | ✅ | ✅ | restricted |
| `C_AuctionHouse.ConfirmPostItem(item, duration, quantity, [bid], [buyout])` |  | ✅ | ✅ | restricted |
| `C_AuctionHouse.FavoritesAreAvailable()` | favoritesAreAvailable | ✅ | ✅ |  |
| `C_AuctionHouse.GetAuctionInfoByID(auctionID)` | priceInfo | ✅ | ✅ |  |
| `C_AuctionHouse.GetAuctionItemSubClasses(classID)` | subClasses | ✅ | ✅ |  |
| `C_AuctionHouse.GetAvailablePostCount(item)` | listCount | ✅ | ✅ |  |
| `C_AuctionHouse.GetBidInfo(bidIndex)` | bid | ✅ | ✅ |  |
| `C_AuctionHouse.GetBidType(bidTypeIndex)` | typeItemKey | ✅ | ✅ |  |
| `C_AuctionHouse.GetBids()` | bids | ✅ | ✅ |  |
| `C_AuctionHouse.GetBrowseResults()` | browseResults | ✅ | ✅ |  |
| `C_AuctionHouse.GetCancelCost(ownedAuctionID)` | cancelCost | ✅ | ✅ |  |
| `C_AuctionHouse.GetCommoditySearchResultInfo(itemID, commoditySearchResultIndex)` | result | ✅ | ✅ |  |
| `C_AuctionHouse.GetCommoditySearchResultsQuantity(itemID)` | totalQuantity | ✅ | ✅ |  |
| `C_AuctionHouse.GetExtraBrowseInfo(itemKey)` | extraInfo | ✅ | ✅ |  |
| `C_AuctionHouse.GetFilterGroups()` | filterGroups | ✅ | ✅ |  |
| `C_AuctionHouse.GetItemCommodityStatus(item)` | isCommodity | ✅ | ✅ |  |
| `C_AuctionHouse.GetItemKeyFromItem(item)` | itemKey | ✅ | ✅ |  |
| `C_AuctionHouse.GetItemKeyInfo(itemKey, restrictQualityToFilter)` | itemKeyInfo | ✅ | ✅ |  |
| `C_AuctionHouse.GetItemKeyRequiredLevel(itemKey)` | requiredLevel | ✅ | ✅ |  |
| `C_AuctionHouse.GetItemKeySampleLink(itemKey)` | sampleItemLink | ✅ | ✅ |  |
| `C_AuctionHouse.GetItemSearchResultInfo(itemKey, itemSearchResultIndex)` | result | ✅ | ✅ |  |
| `C_AuctionHouse.GetItemSearchResultsQuantity(itemKey)` | totalQuantity | ✅ | ✅ |  |
| `C_AuctionHouse.GetMaxBidItemBid()` | maxBid | ✅ | ✅ |  |
| `C_AuctionHouse.GetMaxBidItemBuyout()` | maxBuyout | ✅ | ✅ |  |
| `C_AuctionHouse.GetMaxCommoditySearchResultPrice(itemID)` | maxUnitPrice | ✅ | ✅ |  |
| `C_AuctionHouse.GetMaxItemSearchResultBid(itemKey)` | maxBid | ✅ | ✅ |  |
| `C_AuctionHouse.GetMaxItemSearchResultBuyout(itemKey)` | maxBuyout | ✅ | ✅ |  |
| `C_AuctionHouse.GetMaxOwnedAuctionBid()` | maxBid | ✅ | ✅ |  |
| `C_AuctionHouse.GetMaxOwnedAuctionBuyout()` | maxBuyout | ✅ | ✅ |  |
| `C_AuctionHouse.GetNumBidTypes()` | numBidTypes | ✅ | ✅ |  |
| `C_AuctionHouse.GetNumBids()` | numBids | ✅ | ✅ |  |
| `C_AuctionHouse.GetNumCommoditySearchResults(itemID)` | numSearchResults | ✅ | ✅ |  |
| `C_AuctionHouse.GetNumItemSearchResults(itemKey)` | numItemSearchResults | ✅ | ✅ |  |
| `C_AuctionHouse.GetNumOwnedAuctionTypes()` | numOwnedAuctionTypes | ✅ | ✅ |  |
| `C_AuctionHouse.GetNumOwnedAuctions()` | numOwnedAuctions | ✅ | ✅ |  |
| `C_AuctionHouse.GetNumReplicateItems()` | numReplicateItems | ✅ | ✅ |  |
| `C_AuctionHouse.GetOwnedAuctionInfo(ownedAuctionIndex)` | ownedAuction | ✅ | ✅ |  |
| `C_AuctionHouse.GetOwnedAuctionType(ownedAuctionTypeIndex)` | typeItemKey | ✅ | ✅ |  |
| `C_AuctionHouse.GetOwnedAuctions()` | ownedAuctions | ✅ | ✅ |  |
| `C_AuctionHouse.GetQuoteDurationRemaining()` | quoteDurationSeconds | ✅ | ✅ |  |
| `C_AuctionHouse.GetReplicateItemBattlePetInfo(index)` | creatureID, displayID | ✅ | ✅ |  |
| `C_AuctionHouse.GetReplicateItemInfo(index)` | name, texture, count, qualityID, usable, level, levelType, minBid, minIncrement, buyoutPrice, bidAmount, highBidder, bidderFullName, owner, ownerFullName, saleStatus, itemID, hasAllInfo | ✅ | ✅ |  |
| `C_AuctionHouse.GetReplicateItemLink(index)` | itemLink | ✅ | ✅ |  |
| `C_AuctionHouse.GetReplicateItemTimeLeft(index)` | timeLeft | ✅ | ✅ |  |
| `C_AuctionHouse.GetTimeLeftBandInfo(timeLeftBand)` | timeLeftMinSeconds, timeLeftMaxSeconds | ✅ | ✅ |  |
| `C_AuctionHouse.HasFavorites()` | hasFavorites | ✅ | ✅ |  |
| `C_AuctionHouse.HasFullBidResults()` | hasFullBidResults | ✅ | ✅ |  |
| `C_AuctionHouse.HasFullBrowseResults()` | hasFullBrowseResults | ✅ | ✅ |  |
| `C_AuctionHouse.HasFullCommoditySearchResults(itemID)` | hasFullResults | ✅ | ✅ |  |
| `C_AuctionHouse.HasFullItemSearchResults(itemKey)` | hasFullResults | ✅ | ✅ |  |
| `C_AuctionHouse.HasFullOwnedAuctionResults()` | hasFullOwnedAuctionResults | ✅ | ✅ |  |
| `C_AuctionHouse.HasMaxFavorites()` | hasMaxFavorites | ✅ | ✅ |  |
| `C_AuctionHouse.HasSearchResults(itemKey)` | hasSearchResults | ✅ | ✅ |  |
| `C_AuctionHouse.IsFavoriteItem(itemKey)` | isFavorite | ✅ | ✅ |  |
| `C_AuctionHouse.IsSellItemValid(item, displayError)` | valid | ✅ | ✅ |  |
| `C_AuctionHouse.IsThrottledMessageSystemReady()` | canSendThrottledMessage | ✅ | ✅ |  |
| `C_AuctionHouse.MakeItemKey(itemID, itemLevel, itemSuffix, battlePetSpeciesID)` | itemKey | ✅ | ✅ |  |
| `C_AuctionHouse.PlaceBid(auctionID, bidAmount)` |  | ✅ | ✅ | restricted |
| `C_AuctionHouse.PostCommodity(item, duration, quantity, unitPrice)` | needsConfirmation | ✅ | ✅ | restricted |
| `C_AuctionHouse.PostItem(item, duration, quantity, [bid], [buyout])` | needsConfirmation | ✅ | ✅ | restricted |
| `C_AuctionHouse.QueryBids(sorts, auctionIDs)` |  | ✅ | ✅ |  |
| `C_AuctionHouse.QueryOwnedAuctions(sorts)` |  | ✅ | ✅ |  |
| `C_AuctionHouse.RefreshCommoditySearchResults(itemID)` |  | ✅ | ✅ |  |
| `C_AuctionHouse.RefreshItemSearchResults(itemKey, [minLevelFilter], [maxLevelFilter])` |  | ✅ | ✅ |  |
| `C_AuctionHouse.ReplicateItems()` |  | ✅ | ✅ |  |
| `C_AuctionHouse.RequestMoreBrowseResults()` |  | ✅ | ✅ |  |
| `C_AuctionHouse.RequestMoreCommoditySearchResults(itemID)` | hasFullResults | ✅ | ✅ |  |
| `C_AuctionHouse.RequestMoreItemSearchResults(itemKey)` | hasFullResults | ✅ | ✅ |  |
| `C_AuctionHouse.RequestOwnedAuctionBidderInfo(auctionID)` | bidderName | ✅ | ✅ |  |
| `C_AuctionHouse.SearchForFavorites(sorts)` |  | ✅ | ✅ |  |
| `C_AuctionHouse.SearchForItemKeys(itemKeys, sorts)` |  | ✅ | ✅ |  |
| `C_AuctionHouse.SendBrowseQuery(query)` |  | ✅ | ✅ |  |
| `C_AuctionHouse.SendSearchQuery(itemKey, sorts, separateOwnerItems, minLevelFilter, maxLevelFilter)` |  | ✅ | ✅ |  |
| `C_AuctionHouse.SendSellSearchQuery(itemKey, sorts, separateOwnerItems)` |  | ✅ | ✅ |  |
| `C_AuctionHouse.SetFavoriteItem(itemKey, setFavorite)` |  | ✅ | ✅ |  |
| `C_AuctionHouse.ShouldAutoPopulatePrice()` | shouldAutoPopulatePrice | ✅ | ✅ |  |
| `C_AuctionHouse.StartCommoditiesPurchase(itemID, quantity)` |  | ✅ | ✅ | restricted |
| `C_AuctionHouse.SupportsCopperValues()` | supportsCopperValues | ✅ | ✅ |  |

### Signatures

#### C_AuctionHouse.CalculateCommodityDeposit
```lua
C_AuctionHouse.CalculateCommodityDeposit(itemID: number, duration: luaIndex, quantity: number) -> depositCost: number?
```
Flags: secret args only when untainted

#### C_AuctionHouse.CalculateItemDeposit
```lua
C_AuctionHouse.CalculateItemDeposit(item: ItemLocationMixin, duration: luaIndex, quantity: number) -> depositCost: number?
```
Flags: secret args only when untainted

#### C_AuctionHouse.CanCancelAuction
```lua
C_AuctionHouse.CanCancelAuction(ownedAuctionID: number) -> canCancelAuction: bool
```
Flags: secret args only when untainted

#### C_AuctionHouse.CancelAuction
```lua
C_AuctionHouse.CancelAuction(ownedAuctionID: number)
```
Flags: restricted, secret args only when untainted

#### C_AuctionHouse.CancelCommoditiesPurchase
```lua
C_AuctionHouse.CancelCommoditiesPurchase()
```

#### C_AuctionHouse.CancelSell
```lua
C_AuctionHouse.CancelSell()
```

#### C_AuctionHouse.CloseAuctionHouse
```lua
C_AuctionHouse.CloseAuctionHouse()
```

#### C_AuctionHouse.ConfirmCommoditiesPurchase
```lua
C_AuctionHouse.ConfirmCommoditiesPurchase(itemID: number, quantity: number)
```
Flags: secret args only when untainted

#### C_AuctionHouse.ConfirmPostCommodity
```lua
C_AuctionHouse.ConfirmPostCommodity(item: ItemLocationMixin, duration: luaIndex, quantity: number, unitPrice: BigUInteger)
```
Flags: restricted, secret args only when untainted

#### C_AuctionHouse.ConfirmPostItem
```lua
C_AuctionHouse.ConfirmPostItem(item: ItemLocationMixin, duration: luaIndex, quantity: number, bid: BigUInteger?, buyout: BigUInteger?)
```
Flags: restricted, secret args only when untainted

#### C_AuctionHouse.FavoritesAreAvailable
```lua
C_AuctionHouse.FavoritesAreAvailable() -> favoritesAreAvailable: bool
```

#### C_AuctionHouse.GetAuctionInfoByID
```lua
C_AuctionHouse.GetAuctionInfoByID(auctionID: number) -> priceInfo: AuctionInfo?
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetAuctionItemSubClasses
```lua
C_AuctionHouse.GetAuctionItemSubClasses(classID: number) -> subClasses: number[]
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetAvailablePostCount
```lua
C_AuctionHouse.GetAvailablePostCount(item: ItemLocationMixin) -> listCount: number
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetBidInfo
```lua
C_AuctionHouse.GetBidInfo(bidIndex: luaIndex) -> bid: BidInfo?
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetBidType
```lua
C_AuctionHouse.GetBidType(bidTypeIndex: luaIndex) -> typeItemKey: ItemKey?
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetBids
```lua
C_AuctionHouse.GetBids() -> bids: BidInfo[]
```

#### C_AuctionHouse.GetBrowseResults
```lua
C_AuctionHouse.GetBrowseResults() -> browseResults: BrowseResultInfo[]
```

#### C_AuctionHouse.GetCancelCost
```lua
C_AuctionHouse.GetCancelCost(ownedAuctionID: number) -> cancelCost: BigUInteger
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetCommoditySearchResultInfo
```lua
C_AuctionHouse.GetCommoditySearchResultInfo(itemID: number, commoditySearchResultIndex: luaIndex) -> result: CommoditySearchResultInfo?
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetCommoditySearchResultsQuantity
```lua
C_AuctionHouse.GetCommoditySearchResultsQuantity(itemID: number) -> totalQuantity: number
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetExtraBrowseInfo
```lua
C_AuctionHouse.GetExtraBrowseInfo(itemKey: ItemKey) -> extraInfo: number
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetFilterGroups
```lua
C_AuctionHouse.GetFilterGroups() -> filterGroups: AuctionHouseFilterGroup[]
```

#### C_AuctionHouse.GetItemCommodityStatus
```lua
C_AuctionHouse.GetItemCommodityStatus(item: ItemLocationMixin) -> isCommodity: ItemCommodityStatus
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetItemKeyFromItem
```lua
C_AuctionHouse.GetItemKeyFromItem(item: ItemLocationMixin) -> itemKey: ItemKey
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetItemKeyInfo
```lua
C_AuctionHouse.GetItemKeyInfo(itemKey: ItemKey, restrictQualityToFilter: bool) -> itemKeyInfo: ItemKeyInfo?
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetItemKeyRequiredLevel
```lua
C_AuctionHouse.GetItemKeyRequiredLevel(itemKey: ItemKey) -> requiredLevel: number
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetItemKeySampleLink
> Returns a link for an item in this key's results with player-applied enchants, gems and reforges stripped
```lua
C_AuctionHouse.GetItemKeySampleLink(itemKey: ItemKey) -> sampleItemLink: string?
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetItemSearchResultInfo
```lua
C_AuctionHouse.GetItemSearchResultInfo(itemKey: ItemKey, itemSearchResultIndex: luaIndex) -> result: ItemSearchResultInfo?
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetItemSearchResultsQuantity
```lua
C_AuctionHouse.GetItemSearchResultsQuantity(itemKey: ItemKey) -> totalQuantity: number
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetMaxBidItemBid
```lua
C_AuctionHouse.GetMaxBidItemBid() -> maxBid: BigUInteger?
```

#### C_AuctionHouse.GetMaxBidItemBuyout
```lua
C_AuctionHouse.GetMaxBidItemBuyout() -> maxBuyout: BigUInteger?
```

#### C_AuctionHouse.GetMaxCommoditySearchResultPrice
```lua
C_AuctionHouse.GetMaxCommoditySearchResultPrice(itemID: number) -> maxUnitPrice: BigUInteger?
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetMaxItemSearchResultBid
```lua
C_AuctionHouse.GetMaxItemSearchResultBid(itemKey: ItemKey) -> maxBid: BigUInteger?
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetMaxItemSearchResultBuyout
```lua
C_AuctionHouse.GetMaxItemSearchResultBuyout(itemKey: ItemKey) -> maxBuyout: BigUInteger?
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetMaxOwnedAuctionBid
```lua
C_AuctionHouse.GetMaxOwnedAuctionBid() -> maxBid: BigUInteger?
```

#### C_AuctionHouse.GetMaxOwnedAuctionBuyout
```lua
C_AuctionHouse.GetMaxOwnedAuctionBuyout() -> maxBuyout: BigUInteger?
```

#### C_AuctionHouse.GetNumBidTypes
```lua
C_AuctionHouse.GetNumBidTypes() -> numBidTypes: number
```

#### C_AuctionHouse.GetNumBids
```lua
C_AuctionHouse.GetNumBids() -> numBids: number
```

#### C_AuctionHouse.GetNumCommoditySearchResults
```lua
C_AuctionHouse.GetNumCommoditySearchResults(itemID: number) -> numSearchResults: number
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetNumItemSearchResults
```lua
C_AuctionHouse.GetNumItemSearchResults(itemKey: ItemKey) -> numItemSearchResults: number
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetNumOwnedAuctionTypes
```lua
C_AuctionHouse.GetNumOwnedAuctionTypes() -> numOwnedAuctionTypes: number
```

#### C_AuctionHouse.GetNumOwnedAuctions
```lua
C_AuctionHouse.GetNumOwnedAuctions() -> numOwnedAuctions: number
```

#### C_AuctionHouse.GetNumReplicateItems
```lua
C_AuctionHouse.GetNumReplicateItems() -> numReplicateItems: number
```

#### C_AuctionHouse.GetOwnedAuctionInfo
```lua
C_AuctionHouse.GetOwnedAuctionInfo(ownedAuctionIndex: luaIndex) -> ownedAuction: OwnedAuctionInfo?
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetOwnedAuctionType
```lua
C_AuctionHouse.GetOwnedAuctionType(ownedAuctionTypeIndex: luaIndex) -> typeItemKey: ItemKey?
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetOwnedAuctions
```lua
C_AuctionHouse.GetOwnedAuctions() -> ownedAuctions: OwnedAuctionInfo[]
```

#### C_AuctionHouse.GetQuoteDurationRemaining
```lua
C_AuctionHouse.GetQuoteDurationRemaining() -> quoteDurationSeconds: number
```

#### C_AuctionHouse.GetReplicateItemBattlePetInfo
```lua
C_AuctionHouse.GetReplicateItemBattlePetInfo(index: number) -> creatureID: number, displayID: number
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetReplicateItemInfo
```lua
C_AuctionHouse.GetReplicateItemInfo(index: number) -> name: string?, texture: fileID?, count: number, qualityID: number, usable: bool?, level: number, levelType: string?, minBid: BigUInteger, minIncrement: BigUInteger, buyoutPrice: BigUInteger, bidAmount: BigUInteger, highBidder: string?, bidderFullName: string?, owner: string?, ownerFullName: string?, saleStatus: number, itemID: number, hasAllInfo: bool?
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetReplicateItemLink
```lua
C_AuctionHouse.GetReplicateItemLink(index: number) -> itemLink: string?
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetReplicateItemTimeLeft
```lua
C_AuctionHouse.GetReplicateItemTimeLeft(index: number) -> timeLeft: number
```
Flags: secret args only when untainted

#### C_AuctionHouse.GetTimeLeftBandInfo
```lua
C_AuctionHouse.GetTimeLeftBandInfo(timeLeftBand: AuctionHouseTimeLeftBand) -> timeLeftMinSeconds: number, timeLeftMaxSeconds: number
```
Flags: secret args only when untainted

#### C_AuctionHouse.HasFavorites
```lua
C_AuctionHouse.HasFavorites() -> hasFavorites: bool
```

#### C_AuctionHouse.HasFullBidResults
```lua
C_AuctionHouse.HasFullBidResults() -> hasFullBidResults: bool
```

#### C_AuctionHouse.HasFullBrowseResults
```lua
C_AuctionHouse.HasFullBrowseResults() -> hasFullBrowseResults: bool
```

#### C_AuctionHouse.HasFullCommoditySearchResults
```lua
C_AuctionHouse.HasFullCommoditySearchResults(itemID: number) -> hasFullResults: bool
```
Flags: secret args only when untainted

#### C_AuctionHouse.HasFullItemSearchResults
```lua
C_AuctionHouse.HasFullItemSearchResults(itemKey: ItemKey) -> hasFullResults: bool
```
Flags: secret args only when untainted

#### C_AuctionHouse.HasFullOwnedAuctionResults
```lua
C_AuctionHouse.HasFullOwnedAuctionResults() -> hasFullOwnedAuctionResults: bool
```

#### C_AuctionHouse.HasMaxFavorites
```lua
C_AuctionHouse.HasMaxFavorites() -> hasMaxFavorites: bool
```

#### C_AuctionHouse.HasSearchResults
```lua
C_AuctionHouse.HasSearchResults(itemKey: ItemKey) -> hasSearchResults: bool
```
Flags: secret args only when untainted

#### C_AuctionHouse.IsFavoriteItem
```lua
C_AuctionHouse.IsFavoriteItem(itemKey: ItemKey) -> isFavorite: bool
```
Flags: secret args only when untainted

#### C_AuctionHouse.IsSellItemValid
```lua
C_AuctionHouse.IsSellItemValid(item: ItemLocationMixin, displayError: bool) -> valid: bool
```
Flags: secret args only when untainted

#### C_AuctionHouse.IsThrottledMessageSystemReady
```lua
C_AuctionHouse.IsThrottledMessageSystemReady() -> canSendThrottledMessage: bool
```

#### C_AuctionHouse.MakeItemKey
```lua
C_AuctionHouse.MakeItemKey(itemID: number, itemLevel: number, itemSuffix: number, battlePetSpeciesID: number) -> itemKey: ItemKey
```
Flags: secret args only when untainted

#### C_AuctionHouse.PlaceBid
```lua
C_AuctionHouse.PlaceBid(auctionID: number, bidAmount: BigUInteger)
```
Flags: restricted, secret args only when untainted

#### C_AuctionHouse.PostCommodity
```lua
C_AuctionHouse.PostCommodity(item: ItemLocationMixin, duration: luaIndex, quantity: number, unitPrice: BigUInteger) -> needsConfirmation: bool
```
Flags: restricted, secret args only when untainted

#### C_AuctionHouse.PostItem
```lua
C_AuctionHouse.PostItem(item: ItemLocationMixin, duration: luaIndex, quantity: number, bid: BigUInteger?, buyout: BigUInteger?) -> needsConfirmation: bool
```
Flags: restricted, secret args only when untainted

#### C_AuctionHouse.QueryBids
```lua
C_AuctionHouse.QueryBids(sorts: AuctionHouseSortType[], auctionIDs: number[])
```
Flags: secret args only when untainted

#### C_AuctionHouse.QueryOwnedAuctions
```lua
C_AuctionHouse.QueryOwnedAuctions(sorts: AuctionHouseSortType[])
```
Flags: secret args only when untainted

#### C_AuctionHouse.RefreshCommoditySearchResults
```lua
C_AuctionHouse.RefreshCommoditySearchResults(itemID: number)
```
Flags: secret args only when untainted

#### C_AuctionHouse.RefreshItemSearchResults
```lua
C_AuctionHouse.RefreshItemSearchResults(itemKey: ItemKey, minLevelFilter: number?, maxLevelFilter: number?)
```
Flags: secret args only when untainted

#### C_AuctionHouse.ReplicateItems
> This function should be used in place of an 'allItem' QueryAuctionItems call to query the entire auction house.
```lua
C_AuctionHouse.ReplicateItems()
```

#### C_AuctionHouse.RequestMoreBrowseResults
```lua
C_AuctionHouse.RequestMoreBrowseResults()
```

#### C_AuctionHouse.RequestMoreCommoditySearchResults
```lua
C_AuctionHouse.RequestMoreCommoditySearchResults(itemID: number) -> hasFullResults: bool
```
Flags: secret args only when untainted

#### C_AuctionHouse.RequestMoreItemSearchResults
```lua
C_AuctionHouse.RequestMoreItemSearchResults(itemKey: ItemKey) -> hasFullResults: bool
```
Flags: secret args only when untainted

#### C_AuctionHouse.RequestOwnedAuctionBidderInfo
```lua
C_AuctionHouse.RequestOwnedAuctionBidderInfo(auctionID: number) -> bidderName: cstring
```
Flags: secret args only when untainted

#### C_AuctionHouse.SearchForFavorites
```lua
C_AuctionHouse.SearchForFavorites(sorts: AuctionHouseSortType[])
```
Flags: secret args only when untainted

#### C_AuctionHouse.SearchForItemKeys
```lua
C_AuctionHouse.SearchForItemKeys(itemKeys: ItemKey[], sorts: AuctionHouseSortType[])
```
Flags: secret args only when untainted

#### C_AuctionHouse.SendBrowseQuery
```lua
C_AuctionHouse.SendBrowseQuery(query: AuctionHouseBrowseQuery)
```
Flags: secret args only when untainted

#### C_AuctionHouse.SendSearchQuery
> Search queries are restricted to 100 calls per minute. These should not be used to query the entire auction house. See ReplicateItems
```lua
C_AuctionHouse.SendSearchQuery(itemKey: ItemKey, sorts: AuctionHouseSortType[], separateOwnerItems: bool, minLevelFilter: number, maxLevelFilter: number)
```
Flags: secret args only when untainted

#### C_AuctionHouse.SendSellSearchQuery
> Search queries are restricted to 100 calls per minute. These should not be used to query the entire auction house. See ReplicateItems. ItemKey should have its iLVL and suffix cleared before calling.
```lua
C_AuctionHouse.SendSellSearchQuery(itemKey: ItemKey, sorts: AuctionHouseSortType[], separateOwnerItems: bool)
```
Flags: secret args only when untainted

#### C_AuctionHouse.SetFavoriteItem
```lua
C_AuctionHouse.SetFavoriteItem(itemKey: ItemKey, setFavorite: bool)
```
Flags: secret args only when untainted

#### C_AuctionHouse.ShouldAutoPopulatePrice
```lua
C_AuctionHouse.ShouldAutoPopulatePrice() -> shouldAutoPopulatePrice: bool
```

#### C_AuctionHouse.StartCommoditiesPurchase
```lua
C_AuctionHouse.StartCommoditiesPurchase(itemID: number, quantity: number)
```
Flags: restricted, secret args only when untainted

#### C_AuctionHouse.SupportsCopperValues
```lua
C_AuctionHouse.SupportsCopperValues() -> supportsCopperValues: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `AUCTION_CANCELED` | auctionID | ✅ | ✅ |  |
| `AUCTION_HOUSE_AUCTIONS_EXPIRED` | auctionID | ✅ | ✅ |  |
| `AUCTION_HOUSE_AUCTION_CREATED` | auctionID | ✅ | ✅ |  |
| `AUCTION_HOUSE_BROWSE_FAILURE` |  | ✅ | ✅ |  |
| `AUCTION_HOUSE_BROWSE_RESULTS_ADDED` | addedBrowseResults | ✅ | ✅ |  |
| `AUCTION_HOUSE_BROWSE_RESULTS_UPDATED` |  | ✅ | ✅ |  |
| `AUCTION_HOUSE_CLOSED` |  | ✅ | ✅ |  |
| `AUCTION_HOUSE_DISABLED` |  | ✅ | ✅ |  |
| `AUCTION_HOUSE_FAVORITES_UPDATED` |  | ✅ | ✅ |  |
| `AUCTION_HOUSE_ITEM_DELIVERY_DELAY_UPDATE` | purchasedItemDeliveryDelay, cancelledItemDeliveryDelay | ✅ | ✅ |  |
| `AUCTION_HOUSE_NEW_BID_RECEIVED` | auctionID | ✅ | ✅ |  |
| `AUCTION_HOUSE_NEW_RESULTS_RECEIVED` | itemKey | ✅ | ✅ |  |
| `AUCTION_HOUSE_POST_ERROR` |  | ✅ | ✅ |  |
| `AUCTION_HOUSE_POST_WARNING` |  | ✅ | ✅ |  |
| `AUCTION_HOUSE_PURCHASE_COMPLETED` | auctionID | ✅ | ✅ |  |
| `AUCTION_HOUSE_SCRIPT_DEPRECATED` |  | ✅ | ✅ |  |
| `AUCTION_HOUSE_SHOW` |  | ✅ | ✅ |  |
| `AUCTION_HOUSE_SHOW_COMMODITY_WON_NOTIFICATION` | commodityName, commodityQuantity | ✅ | ✅ |  |
| `AUCTION_HOUSE_SHOW_ERROR` | error | ✅ | ✅ |  |
| `AUCTION_HOUSE_SHOW_FORMATTED_NOTIFICATION` | notification, text, auctionID | ✅ | ✅ |  |
| `AUCTION_HOUSE_SHOW_NOTIFICATION` | notification | ✅ | ✅ |  |
| `AUCTION_HOUSE_THROTTLED_MESSAGE_DROPPED` |  | ✅ | ✅ |  |
| `AUCTION_HOUSE_THROTTLED_MESSAGE_QUEUED` |  | ✅ | ✅ |  |
| `AUCTION_HOUSE_THROTTLED_MESSAGE_RESPONSE_RECEIVED` |  | ✅ | ✅ |  |
| `AUCTION_HOUSE_THROTTLED_MESSAGE_SENT` |  | ✅ | ✅ |  |
| `AUCTION_HOUSE_THROTTLED_SYSTEM_READY` |  | ✅ | ✅ |  |
| `AUCTION_MULTISELL_FAILURE` |  | ✅ | ✅ |  |
| `AUCTION_MULTISELL_START` | numRepetitions | ✅ | ✅ |  |
| `AUCTION_MULTISELL_UPDATE` | createdCount, totalToCreate | ✅ | ✅ |  |
| `BIDS_UPDATED` |  | ✅ | ✅ |  |
| `BID_ADDED` | bidID | ✅ | ✅ |  |
| `COMMODITY_PRICE_UNAVAILABLE` |  | ✅ | ✅ |  |
| `COMMODITY_PRICE_UNAVAILABLE_SELF_FOUND` |  | ✅ | ❌ |  |
| `COMMODITY_PRICE_UPDATED` | updatedUnitPrice, updatedTotalPrice | ✅ | ✅ |  |
| `COMMODITY_PURCHASED` | itemID, quantity | ✅ | ✅ |  |
| `COMMODITY_PURCHASE_FAILED` |  | ✅ | ✅ |  |
| `COMMODITY_PURCHASE_SUCCEEDED` |  | ✅ | ✅ |  |
| `COMMODITY_SEARCH_RESULTS_ADDED` | itemID | ✅ | ✅ |  |
| `COMMODITY_SEARCH_RESULTS_RECEIVED` |  | ✅ | ✅ | unique |
| `COMMODITY_SEARCH_RESULTS_UPDATED` | itemID | ✅ | ✅ | unique |
| `EXTRA_BROWSE_INFO_RECEIVED` | itemID | ✅ | ✅ |  |
| `ITEM_KEY_ITEM_INFO_RECEIVED` | itemID | ✅ | ✅ |  |
| `ITEM_PURCHASED` | itemID | ✅ | ✅ |  |
| `ITEM_SEARCH_RESULTS_ADDED` | itemKey | ✅ | ✅ |  |
| `ITEM_SEARCH_RESULTS_UPDATED` | itemKey, newAuctionID | ✅ | ✅ | unique |
| `OWNED_AUCTIONS_UPDATED` |  | ✅ | ✅ |  |
| `OWNED_AUCTION_BIDDER_INFO_RECEIVED` | auctionID, bidderName | ✅ | ✅ |  |
| `REPLICATE_ITEM_LIST_UPDATE` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### AuctionHouseBrowseQuery (Structure)
| Field | Type | Notes |
|---|---|---|
| `searchString` | string |  |
| `sorts` | AuctionHouseSortType[] |  |
| `minLevel` | number? |  |
| `maxLevel` | number? |  |
| `filters` | AuctionHouseFilter[]? |  |
| `itemClassFilters` | AuctionHouseItemClassFilter[]? |  |

### AuctionHouseFilterCategory (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Uncategorized` | AuctionHouseFilterCategory | = 0 |
| `Equipment` | AuctionHouseFilterCategory | = 1 |
| `Rarity` | AuctionHouseFilterCategory | = 2 |

### AuctionHouseFilterGroup (Structure)
| Field | Type | Notes |
|---|---|---|
| `category` | AuctionHouseFilterCategory |  |
| `filters` | AuctionHouseFilter[] |  |

### AuctionHouseItemClassFilter (Structure)
| Field | Type | Notes |
|---|---|---|
| `classID` | number |  |
| `subClassID` | number? |  |
| `inventoryType` | InventoryType? |  |

### AuctionHouseSortType (Structure)
| Field | Type | Notes |
|---|---|---|
| `sortOrder` | AuctionHouseSortOrder |  |
| `reverseSort` | bool |  |

### AuctionInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `itemKey` | ItemKey |  |
| `itemLink` | string? |  |
| `minBid` | WOWMONEY? |  |
| `bidAmount` | WOWMONEY? |  |
| `buyoutAmount` | WOWMONEY? |  |
| `bidder` | WOWGUID? |  |

### AuctionStatus (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Active` | AuctionStatus | = 0 |
| `Sold` | AuctionStatus | = 1 |

### BidInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `auctionID` | number |  |
| `itemKey` | ItemKey |  |
| `itemLink` | string? |  |
| `timeLeft` | AuctionHouseTimeLeftBand |  |
| `minBid` | BigUInteger? |  |
| `bidAmount` | BigUInteger? |  |
| `buyoutAmount` | BigUInteger? |  |
| `bidder` | WOWGUID? |  |

### BrowseResultInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `itemKey` | ItemKey |  |
| `appearanceLink` | string? |  |
| `totalQuantity` | number |  |
| `minPrice` | BigUInteger |  |
| `containsOwnerItem` | bool |  |

### CommoditySearchResultInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `itemID` | number |  |
| `quantity` | number |  |
| `unitPrice` | BigUInteger |  |
| `auctionID` | number |  |
| `owners` | string[] |  |
| `totalNumberOfOwners` | number |  |
| `timeLeftSeconds` | number? |  |
| `numOwnerItems` | number |  |
| `containsOwnerItem` | bool |  |
| `containsAccountItem` | bool |  |

### ItemCommodityStatus (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Unknown` | ItemCommodityStatus | = 0 |
| `Item` | ItemCommodityStatus | = 1 |
| `Commodity` | ItemCommodityStatus | = 2 |

### ItemKey (Structure)
| Field | Type | Notes |
|---|---|---|
| `itemID` | number |  |
| `itemLevel` | number | default 0 |
| `itemSuffix` | number | default 0 |
| `battlePetSpeciesID` | number | default 0 |

### ItemKeyInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `itemID` | number |  |
| `battlePetSpeciesID` | number |  |
| `itemName` | string |  |
| `battlePetLink` | string? |  |
| `appearanceLink` | string? |  |
| `quality` | ItemQuality |  |
| `iconFileID` | number |  |
| `isPet` | bool |  |
| `isCommodity` | bool |  |
| `isEquipment` | bool |  |

### ItemSearchResultInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `itemKey` | ItemKey |  |
| `owners` | string[] |  |
| `totalNumberOfOwners` | number |  |
| `timeLeft` | AuctionHouseTimeLeftBand |  |
| `auctionID` | number |  |
| `quantity` | number |  |
| `itemLink` | string? |  |
| `containsOwnerItem` | bool |  |
| `containsAccountItem` | bool |  |
| `containsSocketedItem` | bool |  |
| `bidder` | WOWGUID? |  |
| `minBid` | BigUInteger? |  |
| `bidAmount` | BigUInteger? |  |
| `buyoutAmount` | BigUInteger? |  |
| `timeLeftSeconds` | number? |  |

### OwnedAuctionInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `auctionID` | number |  |
| `itemKey` | ItemKey |  |
| `itemLink` | string? |  |
| `status` | AuctionStatus |  |
| `quantity` | number |  |
| `timeLeftSeconds` | number? |  |
| `timeLeft` | AuctionHouseTimeLeftBand? |  |
| `bidAmount` | BigUInteger? |  |
| `buyoutAmount` | BigUInteger? |  |
| `bidder` | string? |  |

### ReplicateItemInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string? |  |
| `texture` | fileID? |  |
| `count` | number |  |
| `qualityID` | number |  |
| `usable` | bool? |  |
| `level` | number |  |
| `levelType` | string? |  |
| `minBid` | BigUInteger |  |
| `minIncrement` | BigUInteger |  |
| `buyoutPrice` | BigUInteger |  |
| `bidAmount` | BigUInteger |  |
| `highBidder` | string? |  |
| `bidderFullName` | string? |  |
| `owner` | string? |  |
| `ownerFullName` | string? |  |
| `saleStatus` | number |  |
| `itemID` | number |  |
| `hasAllInfo` | bool? |  |

