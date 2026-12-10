# CurrencySystem (`C_CurrencyInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ⚠️ yes, but differs from Retail (see marks below)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_CurrencyInfo.CanTransferCurrency(currencyID)` | canTransferCurrency, failureReason | ✅ | ✅ |  |
| `C_CurrencyInfo.DoesCurrentFilterRequireAccountCurrencyData()` | doesCurrentFilterRequireAccountCurrencyData | ✅ | ✅ |  |
| `C_CurrencyInfo.DoesWarModeBonusApply(currencyID)` | warModeApplies, limitOncePerTooltip | ✅ | ✅ |  |
| `C_CurrencyInfo.ExpandCurrencyList(index, expand)` |  | ✅ | ✅ |  |
| `C_CurrencyInfo.FetchCurrencyDataFromAccountCharacters(currencyID)` | accountCurrencyData | ✅ | ✅ |  |
| `C_CurrencyInfo.FetchCurrencyTransferTransactions()` | currencyTransferTransactions | ✅ | ✅ |  |
| `C_CurrencyInfo.GetAzeriteCurrencyID()` | azeriteCurrencyID | ✅ | ✅ |  |
| `C_CurrencyInfo.GetBackpackCurrencyInfo(index)` | info | ✅ | ✅ |  |
| `C_CurrencyInfo.GetBasicCurrencyInfo(currencyType, [quantity])` | info | ✅ | ✅ |  |
| `C_CurrencyInfo.GetCoinIcon(amount)` | result | ✅ | ✅ |  |
| `C_CurrencyInfo.GetCoinText(amount, separator)` | result | ✅ | ✅ |  |
| `C_CurrencyInfo.GetCoinTextureString(amount, fontHeight)` | result | ✅ | ✅ |  |
| `C_CurrencyInfo.GetCostToTransferCurrency(currencyID, quantity)` | totalQuantityConsumed | ✅ | ✅ |  |
| `C_CurrencyInfo.GetCurrencyContainerInfo(currencyType, quantity)` | info | ✅ | ✅ |  |
| `C_CurrencyInfo.GetCurrencyDescription(type)` | description | ✅ | ✅ |  |
| `C_CurrencyInfo.GetCurrencyFilter()` | filterType | ✅ | ✅ |  |
| `C_CurrencyInfo.GetCurrencyIDFromLink(currencyLink)` | currencyID | ✅ | ✅ |  |
| `C_CurrencyInfo.GetCurrencyInfo(type)` | info | ✅ | ✅ |  |
| `C_CurrencyInfo.GetCurrencyInfoFromLink(link)` | info | ✅ | ✅ |  |
| `C_CurrencyInfo.GetCurrencyLink(type, [amount])` | link | ✅ | ✅ |  |
| `C_CurrencyInfo.GetCurrencyListInfo(index)` | info | ✅ | ✅ |  |
| `C_CurrencyInfo.GetCurrencyListLink(index)` | link | ✅ | ✅ |  |
| `C_CurrencyInfo.GetCurrencyListSize()` | currencyListSize | ✅ | ✅ |  |
| `C_CurrencyInfo.GetDragonIslesSuppliesCurrencyID()` | dragonIslesSuppliesCurrencyID | ✅ | ✅ |  |
| `C_CurrencyInfo.GetFactionGrantedByCurrency(currencyID)` | factionID | ✅ | ✅ |  |
| `C_CurrencyInfo.GetMaxTransferableAmountFromQuantity(currencyID, requestedQuantity)` | maxTransferableAmount | ✅ | ✅ |  |
| `C_CurrencyInfo.GetPlayerCurrencyCategoryInfo(categoryID, includeAccountWide)` | info | ✅ | ✅ |  |
| `C_CurrencyInfo.GetVcBalanceForTalebound()` | balance | ✅ | ❌ | restricted |
| `C_CurrencyInfo.GetWarResourcesCurrencyID()` | warResourceCurrencyID | ✅ | ✅ |  |
| `C_CurrencyInfo.IsAccountCharacterCurrencyDataReady()` | isReady | ✅ | ✅ |  |
| `C_CurrencyInfo.IsAccountTransferableCurrency(currencyID)` | isAccountTransferableCurrency | ✅ | ✅ |  |
| `C_CurrencyInfo.IsAccountWideCurrency(currencyID)` | isAccountWideCurrency | ✅ | ✅ |  |
| `C_CurrencyInfo.IsCurrencyContainer(currencyID, quantity)` | isCurrencyContainer | ✅ | ✅ |  |
| `C_CurrencyInfo.IsCurrencyTransferInProgress()` | currencyTransferInProgress | ✅ | ✅ |  |
| `C_CurrencyInfo.IsCurrencyTransferTransactionDataReady()` | isReady | ✅ | ✅ |  |
| `C_CurrencyInfo.PickupCurrency(type)` |  | ✅ | ✅ |  |
| `C_CurrencyInfo.PlayerHasMaxQuantity(currencyID)` | hasMaxQuantity | ✅ | ✅ |  |
| `C_CurrencyInfo.PlayerHasMaxWeeklyQuantity(currencyID)` | hasMaxWeeklyQuantity | ✅ | ✅ |  |
| `C_CurrencyInfo.RequestCurrencyDataForAccountCharacters()` |  | ✅ | ✅ |  |
| `C_CurrencyInfo.RequestCurrencyFromAccountCharacter(sourceCharacterGUID, currencyID, quantity)` |  | ✅ | ✅ | restricted |
| `C_CurrencyInfo.SetCurrencyBackpack(index, backpack)` |  | ✅ | ✅ |  |
| `C_CurrencyInfo.SetCurrencyBackpackByID(currencyType, backpack)` |  | ✅ | ✅ |  |
| `C_CurrencyInfo.SetCurrencyFilter(filterType)` |  | ✅ | ✅ | restricted |
| `C_CurrencyInfo.SetCurrencyUnused(index, unused)` |  | ✅ | ✅ |  |

### Signatures

#### C_CurrencyInfo.CanTransferCurrency
```lua
C_CurrencyInfo.CanTransferCurrency(currencyID: number) -> canTransferCurrency: bool, failureReason: AccountCurrencyTransferResult?
```
Flags: secret args only when untainted

#### C_CurrencyInfo.DoesCurrentFilterRequireAccountCurrencyData
```lua
C_CurrencyInfo.DoesCurrentFilterRequireAccountCurrencyData() -> doesCurrentFilterRequireAccountCurrencyData: bool
```

#### C_CurrencyInfo.DoesWarModeBonusApply
```lua
C_CurrencyInfo.DoesWarModeBonusApply(currencyID: number) -> warModeApplies: bool?, limitOncePerTooltip: bool?
```
Flags: secret args only when untainted

#### C_CurrencyInfo.ExpandCurrencyList
```lua
C_CurrencyInfo.ExpandCurrencyList(index: luaIndex, expand: bool)
```
Flags: secret args only when untainted

#### C_CurrencyInfo.FetchCurrencyDataFromAccountCharacters
```lua
C_CurrencyInfo.FetchCurrencyDataFromAccountCharacters(currencyID: number) -> accountCurrencyData: CharacterCurrencyData[]
```
Flags: secret args only when untainted

#### C_CurrencyInfo.FetchCurrencyTransferTransactions
```lua
C_CurrencyInfo.FetchCurrencyTransferTransactions() -> currencyTransferTransactions: CurrencyTransferTransaction[]
```

#### C_CurrencyInfo.GetAzeriteCurrencyID
```lua
C_CurrencyInfo.GetAzeriteCurrencyID() -> azeriteCurrencyID: number
```

#### C_CurrencyInfo.GetBackpackCurrencyInfo
```lua
C_CurrencyInfo.GetBackpackCurrencyInfo(index: luaIndex) -> info: BackpackCurrencyInfo
```
Flags: secret args only when untainted

#### C_CurrencyInfo.GetBasicCurrencyInfo
```lua
C_CurrencyInfo.GetBasicCurrencyInfo(currencyType: number, quantity: number?) -> info: CurrencyDisplayInfo
```
Flags: secret args only when untainted

#### C_CurrencyInfo.GetCoinIcon
```lua
C_CurrencyInfo.GetCoinIcon(amount: WOWMONEY) -> result: fileID
```
Flags: secret args only when untainted

#### C_CurrencyInfo.GetCoinText
```lua
C_CurrencyInfo.GetCoinText(amount: WOWMONEY, separator: cstring) -> result: cstring
```
Flags: secret args only when untainted

#### C_CurrencyInfo.GetCoinTextureString
```lua
C_CurrencyInfo.GetCoinTextureString(amount: WOWMONEY, fontHeight: number) -> result: cstring
```
Flags: secret args only when untainted

#### C_CurrencyInfo.GetCostToTransferCurrency
```lua
C_CurrencyInfo.GetCostToTransferCurrency(currencyID: number, quantity: number) -> totalQuantityConsumed: number?
```
Flags: secret args only when untainted

#### C_CurrencyInfo.GetCurrencyContainerInfo
```lua
C_CurrencyInfo.GetCurrencyContainerInfo(currencyType: number, quantity: number) -> info: CurrencyDisplayInfo
```
Flags: secret args only when untainted

#### C_CurrencyInfo.GetCurrencyDescription
```lua
C_CurrencyInfo.GetCurrencyDescription(type: number) -> description: cstring
```
Flags: secret args only when untainted

#### C_CurrencyInfo.GetCurrencyFilter
```lua
C_CurrencyInfo.GetCurrencyFilter() -> filterType: CurrencyFilterType
```

#### C_CurrencyInfo.GetCurrencyIDFromLink
```lua
C_CurrencyInfo.GetCurrencyIDFromLink(currencyLink: cstring) -> currencyID: number
```
Flags: secret args only when untainted

#### C_CurrencyInfo.GetCurrencyInfo
```lua
C_CurrencyInfo.GetCurrencyInfo(type: number) -> info: CurrencyInfo
```
Flags: secret args only when untainted

#### C_CurrencyInfo.GetCurrencyInfoFromLink
```lua
C_CurrencyInfo.GetCurrencyInfoFromLink(link: string) -> info: CurrencyInfo
```
Flags: secret args only when untainted

#### C_CurrencyInfo.GetCurrencyLink
```lua
C_CurrencyInfo.GetCurrencyLink(type: number, amount: number?) -> link: cstring
```
Flags: secret args only when untainted

#### C_CurrencyInfo.GetCurrencyListInfo
```lua
C_CurrencyInfo.GetCurrencyListInfo(index: luaIndex) -> info: CurrencyInfo
```
Flags: secret args only when untainted

#### C_CurrencyInfo.GetCurrencyListLink
```lua
C_CurrencyInfo.GetCurrencyListLink(index: luaIndex) -> link: cstring
```
Flags: secret args only when untainted

#### C_CurrencyInfo.GetCurrencyListSize
```lua
C_CurrencyInfo.GetCurrencyListSize() -> currencyListSize: number
```

#### C_CurrencyInfo.GetDragonIslesSuppliesCurrencyID
```lua
C_CurrencyInfo.GetDragonIslesSuppliesCurrencyID() -> dragonIslesSuppliesCurrencyID: number
```

#### C_CurrencyInfo.GetFactionGrantedByCurrency
> Gets the faction ID for currency that is immediately converted into reputation with that faction instead.
```lua
C_CurrencyInfo.GetFactionGrantedByCurrency(currencyID: number) -> factionID: number?
```
Flags: secret args only when untainted

#### C_CurrencyInfo.GetMaxTransferableAmountFromQuantity
```lua
C_CurrencyInfo.GetMaxTransferableAmountFromQuantity(currencyID: number, requestedQuantity: number) -> maxTransferableAmount: number?
```
Flags: secret args only when untainted

#### C_CurrencyInfo.GetPlayerCurrencyCategoryInfo
```lua
C_CurrencyInfo.GetPlayerCurrencyCategoryInfo(categoryID: number, includeAccountWide: bool) -> info: PlayerCurrencyCategoryInfo
```
Flags: secret args only when untainted

#### C_CurrencyInfo.GetVcBalanceForTalebound
```lua
C_CurrencyInfo.GetVcBalanceForTalebound() -> balance: number
```
Not in Forever.
Flags: restricted

#### C_CurrencyInfo.GetWarResourcesCurrencyID
```lua
C_CurrencyInfo.GetWarResourcesCurrencyID() -> warResourceCurrencyID: number
```

#### C_CurrencyInfo.IsAccountCharacterCurrencyDataReady
```lua
C_CurrencyInfo.IsAccountCharacterCurrencyDataReady() -> isReady: bool
```

#### C_CurrencyInfo.IsAccountTransferableCurrency
```lua
C_CurrencyInfo.IsAccountTransferableCurrency(currencyID: number) -> isAccountTransferableCurrency: bool
```
Flags: secret args only when untainted

#### C_CurrencyInfo.IsAccountWideCurrency
```lua
C_CurrencyInfo.IsAccountWideCurrency(currencyID: number) -> isAccountWideCurrency: bool
```
Flags: secret args only when untainted

#### C_CurrencyInfo.IsCurrencyContainer
```lua
C_CurrencyInfo.IsCurrencyContainer(currencyID: number, quantity: number) -> isCurrencyContainer: bool
```
Flags: secret args only when untainted

#### C_CurrencyInfo.IsCurrencyTransferInProgress
```lua
C_CurrencyInfo.IsCurrencyTransferInProgress() -> currencyTransferInProgress: bool
```

#### C_CurrencyInfo.IsCurrencyTransferTransactionDataReady
```lua
C_CurrencyInfo.IsCurrencyTransferTransactionDataReady() -> isReady: bool
```

#### C_CurrencyInfo.PickupCurrency
```lua
C_CurrencyInfo.PickupCurrency(type: number)
```
Flags: secret args only when untainted

#### C_CurrencyInfo.PlayerHasMaxQuantity
```lua
C_CurrencyInfo.PlayerHasMaxQuantity(currencyID: number) -> hasMaxQuantity: bool
```
Flags: secret args only when untainted

#### C_CurrencyInfo.PlayerHasMaxWeeklyQuantity
```lua
C_CurrencyInfo.PlayerHasMaxWeeklyQuantity(currencyID: number) -> hasMaxWeeklyQuantity: bool
```
Flags: secret args only when untainted

#### C_CurrencyInfo.RequestCurrencyDataForAccountCharacters
```lua
C_CurrencyInfo.RequestCurrencyDataForAccountCharacters()
```

#### C_CurrencyInfo.RequestCurrencyFromAccountCharacter
```lua
C_CurrencyInfo.RequestCurrencyFromAccountCharacter(sourceCharacterGUID: WOWGUID, currencyID: number, quantity: number)
```
Flags: restricted, secret args only when untainted

#### C_CurrencyInfo.SetCurrencyBackpack
```lua
C_CurrencyInfo.SetCurrencyBackpack(index: luaIndex, backpack: bool)
```
Flags: secret args only when untainted

#### C_CurrencyInfo.SetCurrencyBackpackByID
```lua
C_CurrencyInfo.SetCurrencyBackpackByID(currencyType: number, backpack: bool)
```
Flags: secret args only when untainted

#### C_CurrencyInfo.SetCurrencyFilter
```lua
C_CurrencyInfo.SetCurrencyFilter(filterType: CurrencyFilterType)
```
Flags: restricted, secret args only when untainted

#### C_CurrencyInfo.SetCurrencyUnused
```lua
C_CurrencyInfo.SetCurrencyUnused(index: luaIndex, unused: bool)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ACCOUNT_CHARACTER_CURRENCY_DATA_RECEIVED` |  | ✅ | ✅ |  |
| `ACCOUNT_MONEY` |  | ✅ | ✅ |  |
| `CURRENCY_DISPLAY_UPDATE` | currencyType, quantity, quantityChange, quantityGainSource, destroyReason | ✅ | ✅ |  |
| `CURRENCY_TRANSFER_FAILED` | failureReason | ✅ | ✅ |  |
| `CURRENCY_TRANSFER_INITIATED` |  | ✅ | ✅ |  |
| `CURRENCY_TRANSFER_LOG_UPDATE` |  | ✅ | ✅ |  |
| `CURRENCY_TRANSFER_SUCCESS` |  | ✅ | ✅ |  |
| `PLAYER_MONEY` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### BackpackCurrencyInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `quantity` | number |  |
| `iconFileID` | fileID |  |
| `currencyTypesID` | number |  |

### CharacterCurrencyData (Structure)
| Field | Type | Notes |
|---|---|---|
| `characterGUID` | WOWGUID |  |
| `characterName` | string |  |
| `fullCharacterName` | string |  |
| `currencyID` | number |  |
| `quantity` | number |  |

### CurrencyDisplayInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `description` | string |  |
| `icon` | number |  |
| `quality` | number |  |
| `displayAmount` | number |  |
| `actualAmount` | number |  |

### CurrencyInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `description` | cstring |  |
| `currencyID` | number |  |
| `isHeader` | bool |  |
| `isHeaderExpanded` | bool |  |
| `currencyListDepth` | number |  |
| `isTypeUnused` | bool |  |
| `isShowInBackpack` | bool |  |
| `quantity` | number |  |
| `trackedQuantity` | number |  |
| `iconFileID` | fileID |  |
| `maxQuantity` | number |  |
| `canEarnPerWeek` | bool |  |
| `quantityEarnedThisWeek` | number |  |
| `isTradeable` | bool |  |
| `quality` | ItemQuality |  |
| `maxWeeklyQuantity` | number |  |
| `totalEarned` | number |  |
| `discovered` | bool |  |
| `useTotalEarnedForMaxQty` | bool |  |
| `isAccountWide` | bool |  |
| `isAccountTransferable` | bool |  |
| `transferPercentage` | number? |  |
| `rechargingCycleDurationMS` | number |  |
| `rechargingAmountPerCycle` | number |  |

### CurrencyTransferTransaction (Structure)
| Field | Type | Notes |
|---|---|---|
| `sourceCharacterGUID` | WOWGUID |  |
| `sourceCharacterName` | string | default  |
| `fullSourceCharacterName` | string | default  |
| `destinationCharacterGUID` | WOWGUID |  |
| `destinationCharacterName` | string | default  |
| `fullDestinationCharacterName` | string | default  |
| `currencyType` | number |  |
| `quantityTransferred` | number |  |
| `totalQuantityConsumed` | number |  |
| `timestamp` | time_t |  |

### PlayerCurrencyCategoryInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `categoryName` | cstring |  |
| `currencyTypes` | number[] |  |
| `childCategories` | number[] |  |

