# CraftingOrderUI (`C_CraftingOrders`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_CraftingOrders.AreOrderNotesDisabled()` | areNotesDisabled | ✅ | ✅ |  |
| `C_CraftingOrders.CalculateCraftingOrderPostingFee(skillLineAbilityID, orderType, orderDuration)` | deposit | ✅ | ✅ |  |
| `C_CraftingOrders.CanOrderSkillAbility(skillLineAbilityID)` | canOrder | ✅ | ✅ |  |
| `C_CraftingOrders.CancelOrder(orderID)` |  | ✅ | ✅ |  |
| `C_CraftingOrders.ClaimOrder(orderID, profession)` |  | ✅ | ✅ | restricted |
| `C_CraftingOrders.CloseCrafterCraftingOrders()` |  | ✅ | ✅ |  |
| `C_CraftingOrders.CloseCustomerCraftingOrders()` |  | ✅ | ✅ |  |
| `C_CraftingOrders.FulfillOrder(orderID, crafterNote, profession)` |  | ✅ | ✅ |  |
| `C_CraftingOrders.GetClaimedOrder()` | order | ✅ | ✅ |  |
| `C_CraftingOrders.GetCrafterBuckets()` | buckets | ✅ | ✅ |  |
| `C_CraftingOrders.GetCrafterOrders()` | orders | ✅ | ✅ |  |
| `C_CraftingOrders.GetCraftingOrderTime()` | time | ✅ | ✅ |  |
| `C_CraftingOrders.GetCustomerCategories()` | categories | ✅ | ✅ |  |
| `C_CraftingOrders.GetCustomerOptions(params)` | results | ✅ | ✅ |  |
| `C_CraftingOrders.GetCustomerOrders()` | customerOrders | ✅ | ✅ |  |
| `C_CraftingOrders.GetDefaultOrdersSkillLine()` | skillLineID | ✅ | ✅ |  |
| `C_CraftingOrders.GetMyOrders()` | myOrders | ✅ | ✅ |  |
| `C_CraftingOrders.GetNumFavoriteCustomerOptions()` | numFavorites | ✅ | ✅ |  |
| `C_CraftingOrders.GetOrderClaimInfo(profession)` | claimInfo | ✅ | ✅ |  |
| `C_CraftingOrders.GetPersonalOrdersInfo()` | infos | ✅ | ✅ |  |
| `C_CraftingOrders.HasFavoriteCustomerOptions()` | hasFavorites | ✅ | ✅ |  |
| `C_CraftingOrders.IsCustomerOptionFavorited(recipeID)` | favorited | ✅ | ✅ |  |
| `C_CraftingOrders.ListMyOrders(request)` |  | ✅ | ✅ |  |
| `C_CraftingOrders.OpenCrafterCraftingOrders()` |  | ✅ | ✅ |  |
| `C_CraftingOrders.OpenCustomerCraftingOrders()` |  | ✅ | ✅ |  |
| `C_CraftingOrders.OrderCanBeRecrafted(orderID)` | recraftable | ✅ | ✅ |  |
| `C_CraftingOrders.ParseCustomerOptions()` |  | ✅ | ✅ |  |
| `C_CraftingOrders.PlaceNewOrder(orderInfo)` |  | ✅ | ✅ | restricted |
| `C_CraftingOrders.RejectOrder(orderID, crafterNote, profession)` |  | ✅ | ✅ |  |
| `C_CraftingOrders.ReleaseOrder(orderID, profession)` |  | ✅ | ✅ |  |
| `C_CraftingOrders.RequestCrafterOrders(request)` |  | ✅ | ✅ |  |
| `C_CraftingOrders.RequestCustomerOrders(request)` |  | ✅ | ✅ |  |
| `C_CraftingOrders.SetCustomerOptionFavorited(recipeID, favorited)` |  | ✅ | ✅ |  |
| `C_CraftingOrders.ShouldShowCraftingOrderTab()` | showTab | ✅ | ✅ |  |
| `C_CraftingOrders.SkillLineHasOrders(skillLineID)` | hasOrders | ✅ | ✅ |  |
| `C_CraftingOrders.UpdateIgnoreList()` |  | ✅ | ✅ |  |

### Signatures

#### C_CraftingOrders.AreOrderNotesDisabled
```lua
C_CraftingOrders.AreOrderNotesDisabled() -> areNotesDisabled: bool
```

#### C_CraftingOrders.CalculateCraftingOrderPostingFee
```lua
C_CraftingOrders.CalculateCraftingOrderPostingFee(skillLineAbilityID: number, orderType: CraftingOrderType, orderDuration: CraftingOrderDuration) -> deposit: WOWMONEY
```
Flags: secret args only when untainted

#### C_CraftingOrders.CanOrderSkillAbility
```lua
C_CraftingOrders.CanOrderSkillAbility(skillLineAbilityID: number) -> canOrder: bool
```
Flags: secret args only when untainted

#### C_CraftingOrders.CancelOrder
```lua
C_CraftingOrders.CancelOrder(orderID: BigUInteger)
```
Flags: secret args only when untainted

#### C_CraftingOrders.ClaimOrder
```lua
C_CraftingOrders.ClaimOrder(orderID: BigUInteger, profession: Profession)
```
Flags: restricted, secret args only when untainted

#### C_CraftingOrders.CloseCrafterCraftingOrders
```lua
C_CraftingOrders.CloseCrafterCraftingOrders()
```

#### C_CraftingOrders.CloseCustomerCraftingOrders
```lua
C_CraftingOrders.CloseCustomerCraftingOrders()
```

#### C_CraftingOrders.FulfillOrder
```lua
C_CraftingOrders.FulfillOrder(orderID: BigUInteger, crafterNote: string, profession: Profession)
```
Flags: secret args only when untainted

#### C_CraftingOrders.GetClaimedOrder
```lua
C_CraftingOrders.GetClaimedOrder() -> order: CraftingOrderInfo?
```

#### C_CraftingOrders.GetCrafterBuckets
```lua
C_CraftingOrders.GetCrafterBuckets() -> buckets: CraftingOrderBucketInfo[]
```

#### C_CraftingOrders.GetCrafterOrders
```lua
C_CraftingOrders.GetCrafterOrders() -> orders: CraftingOrderInfo[]
```

#### C_CraftingOrders.GetCraftingOrderTime
```lua
C_CraftingOrders.GetCraftingOrderTime() -> time: BigUInteger
```

#### C_CraftingOrders.GetCustomerCategories
```lua
C_CraftingOrders.GetCustomerCategories() -> categories: CraftingOrderCustomerCategory[]
```

#### C_CraftingOrders.GetCustomerOptions
```lua
C_CraftingOrders.GetCustomerOptions(params: CraftingOrderCustomerSearchParams) -> results: CraftingOrderCustomerSearchResults
```
Flags: secret args only when untainted

#### C_CraftingOrders.GetCustomerOrders
```lua
C_CraftingOrders.GetCustomerOrders() -> customerOrders: CraftingOrderInfo[]
```

#### C_CraftingOrders.GetDefaultOrdersSkillLine
```lua
C_CraftingOrders.GetDefaultOrdersSkillLine() -> skillLineID: number?
```

#### C_CraftingOrders.GetMyOrders
```lua
C_CraftingOrders.GetMyOrders() -> myOrders: CraftingOrderInfo[]
```

#### C_CraftingOrders.GetNumFavoriteCustomerOptions
```lua
C_CraftingOrders.GetNumFavoriteCustomerOptions() -> numFavorites: BigUInteger
```

#### C_CraftingOrders.GetOrderClaimInfo
```lua
C_CraftingOrders.GetOrderClaimInfo(profession: Profession) -> claimInfo: CraftingOrderClaimsRemainingInfo
```
Flags: secret args only when untainted

#### C_CraftingOrders.GetPersonalOrdersInfo
```lua
C_CraftingOrders.GetPersonalOrdersInfo() -> infos: CraftingOrderPersonalOrdersInfo[]
```

#### C_CraftingOrders.HasFavoriteCustomerOptions
```lua
C_CraftingOrders.HasFavoriteCustomerOptions() -> hasFavorites: bool
```

#### C_CraftingOrders.IsCustomerOptionFavorited
```lua
C_CraftingOrders.IsCustomerOptionFavorited(recipeID: number) -> favorited: bool
```
Flags: secret args only when untainted

#### C_CraftingOrders.ListMyOrders
```lua
C_CraftingOrders.ListMyOrders(request: CraftingOrderRequestMyOrdersInfo)
```
Flags: secret args only when untainted

#### C_CraftingOrders.OpenCrafterCraftingOrders
```lua
C_CraftingOrders.OpenCrafterCraftingOrders()
```

#### C_CraftingOrders.OpenCustomerCraftingOrders
```lua
C_CraftingOrders.OpenCustomerCraftingOrders()
```

#### C_CraftingOrders.OrderCanBeRecrafted
```lua
C_CraftingOrders.OrderCanBeRecrafted(orderID: BigUInteger) -> recraftable: bool
```
Flags: secret args only when untainted

#### C_CraftingOrders.ParseCustomerOptions
```lua
C_CraftingOrders.ParseCustomerOptions()
```

#### C_CraftingOrders.PlaceNewOrder
```lua
C_CraftingOrders.PlaceNewOrder(orderInfo: NewCraftingOrderInfo)
```
Flags: restricted, secret args only when untainted

#### C_CraftingOrders.RejectOrder
```lua
C_CraftingOrders.RejectOrder(orderID: BigUInteger, crafterNote: string, profession: Profession)
```
Flags: secret args only when untainted

#### C_CraftingOrders.ReleaseOrder
```lua
C_CraftingOrders.ReleaseOrder(orderID: BigUInteger, profession: Profession)
```
Flags: secret args only when untainted

#### C_CraftingOrders.RequestCrafterOrders
```lua
C_CraftingOrders.RequestCrafterOrders(request: CraftingOrderRequestInfo)
```
Flags: secret args only when untainted

#### C_CraftingOrders.RequestCustomerOrders
```lua
C_CraftingOrders.RequestCustomerOrders(request: CraftingOrderRequestInfo)
```
Flags: secret args only when untainted

#### C_CraftingOrders.SetCustomerOptionFavorited
```lua
C_CraftingOrders.SetCustomerOptionFavorited(recipeID: number, favorited: bool)
```
Flags: secret args only when untainted

#### C_CraftingOrders.ShouldShowCraftingOrderTab
```lua
C_CraftingOrders.ShouldShowCraftingOrderTab() -> showTab: bool
```

#### C_CraftingOrders.SkillLineHasOrders
```lua
C_CraftingOrders.SkillLineHasOrders(skillLineID: number) -> hasOrders: bool
```
Flags: secret args only when untainted

#### C_CraftingOrders.UpdateIgnoreList
```lua
C_CraftingOrders.UpdateIgnoreList()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `CRAFTINGORDERS_CAN_REQUEST` |  | ✅ | ✅ |  |
| `CRAFTINGORDERS_CLAIMED_ORDER_ADDED` |  | ✅ | ✅ |  |
| `CRAFTINGORDERS_CLAIMED_ORDER_REMOVED` |  | ✅ | ✅ |  |
| `CRAFTINGORDERS_CLAIMED_ORDER_UPDATED` | orderID | ✅ | ✅ |  |
| `CRAFTINGORDERS_CLAIM_ORDER_RESPONSE` | result, orderID | ✅ | ✅ |  |
| `CRAFTINGORDERS_CRAFT_ORDER_RESPONSE` | result, orderID | ✅ | ✅ |  |
| `CRAFTINGORDERS_CUSTOMER_FAVORITES_CHANGED` |  | ✅ | ✅ |  |
| `CRAFTINGORDERS_CUSTOMER_OPTIONS_PARSED` |  | ✅ | ✅ |  |
| `CRAFTINGORDERS_DISPLAY_CRAFTER_FULFILLED_MSG` | orderTypeString, itemNameString, playerNameString, tipAmount, quantityCrafted | ✅ | ✅ |  |
| `CRAFTINGORDERS_FULFILL_ORDER_RESPONSE` | result, orderID | ✅ | ✅ |  |
| `CRAFTINGORDERS_HIDE_CRAFTER` |  | ✅ | ✅ |  |
| `CRAFTINGORDERS_HIDE_CUSTOMER` |  | ✅ | ✅ |  |
| `CRAFTINGORDERS_ORDER_CANCEL_RESPONSE` | result | ✅ | ✅ |  |
| `CRAFTINGORDERS_ORDER_PLACEMENT_RESPONSE` | result | ✅ | ✅ |  |
| `CRAFTINGORDERS_REJECT_ORDER_RESPONSE` | result, orderID | ✅ | ✅ |  |
| `CRAFTINGORDERS_RELEASE_ORDER_RESPONSE` | result, orderID | ✅ | ✅ |  |
| `CRAFTINGORDERS_SHOW_CRAFTER` |  | ✅ | ✅ |  |
| `CRAFTINGORDERS_SHOW_CUSTOMER` |  | ✅ | ✅ |  |
| `CRAFTINGORDERS_UNEXPECTED_ERROR` |  | ✅ | ✅ |  |
| `CRAFTINGORDERS_UPDATE_CUSTOMER_NAME` | customerName, orderID | ✅ | ✅ |  |
| `CRAFTINGORDERS_UPDATE_ORDER_COUNT` | orderType, numOrders | ✅ | ✅ |  |
| `CRAFTINGORDERS_UPDATE_PERSONAL_ORDER_COUNTS` |  | ✅ | ✅ |  |
| `CRAFTINGORDERS_UPDATE_REWARDS` | npcOrderRewards, orderID | ✅ | ✅ |  |
| `CRAFTING_HOUSE_DISABLED` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### CraftingOrderRequestInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `orderType` | CraftingOrderType |  |
| `selectedSkillLineAbility` | number? |  |
| `searchFavorites` | bool |  |
| `initialNonPublicSearch` | bool |  |
| `primarySort` | CraftingOrderSortInfo |  |
| `secondarySort` | CraftingOrderSortInfo |  |
| `forCrafter` | bool |  |
| `offset` | number |  |
| `callback` | CraftingOrderRequestCallback |  |
| `profession` | Profession? |  |

### CraftingOrderRequestMyOrdersInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `primarySort` | CraftingOrderSortInfo |  |
| `secondarySort` | CraftingOrderSortInfo |  |
| `offset` | number |  |
| `callback` | CraftingOrderRequestMyOrdersCallback |  |

