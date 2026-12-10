# HousingUI (`C_Housing`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Housing.AcceptNeighborhoodOwnership()` |  | ✅ | ✅ |  |
| `C_Housing.CanEditCharter()` | canEditCharter | ✅ | ✅ |  |
| `C_Housing.CanTakeReportScreenshot(plotIndex)` | reason | ✅ | ✅ |  |
| `C_Housing.CreateGuildNeighborhood(neighborhoodName)` |  | ✅ | ✅ |  |
| `C_Housing.CreateNeighborhoodCharter(neighborhoodName)` |  | ✅ | ✅ |  |
| `C_Housing.DeclineNeighborhoodOwnership()` |  | ✅ | ✅ |  |
| `C_Housing.DoesFactionMatchNeighborhood(neighborhoodGUID)` | factionMatches | ✅ | ✅ |  |
| `C_Housing.EditNeighborhoodCharter(neighborhoodName)` |  | ✅ | ✅ |  |
| `C_Housing.GetCurrentHouseInfo()` | houseInfo | ✅ | ✅ |  |
| `C_Housing.GetCurrentHouseLevelFavor(houseGuid)` |  | ✅ | ✅ |  |
| `C_Housing.GetCurrentHouseRefundAmount()` | refundAmount | ✅ | ✅ |  |
| `C_Housing.GetCurrentNeighborhoodGUID()` | neighborhoodGUID | ✅ | ✅ |  |
| `C_Housing.GetHouseLevelFavorForLevel(level)` | houseFavor | ✅ | ✅ |  |
| `C_Housing.GetHouseLevelRewardsForLevel(level)` |  | ✅ | ✅ |  |
| `C_Housing.GetHousingAccessFlags()` | accessFlags | ✅ | ✅ |  |
| `C_Housing.GetMaxHouseLevel()` | level | ✅ | ✅ |  |
| `C_Housing.GetNeighborhoodTextureSuffix(neighborhoodGUID)` | neighborhoodTextureSuffix | ✅ | ✅ |  |
| `C_Housing.GetOthersOwnedHouses([playerGUID], [bnetID], isInPlayersGuild)` |  | ✅ | ✅ |  |
| `C_Housing.GetPlayerOwnedHouses()` |  | ✅ | ✅ |  |
| `C_Housing.GetTrackedHouseGuid()` | trackedHouse | ✅ | ✅ |  |
| `C_Housing.GetUIMapIDForNeighborhood(neighborhoodGuid)` | uiMapID | ✅ | ✅ |  |
| `C_Housing.GetVisitCooldownInfo()` | spellCooldownInfo | ✅ | ✅ |  |
| `C_Housing.HasHousingExpansionAccess()` | hasAccess | ✅ | ✅ |  |
| `C_Housing.HouseFinderDeclineNeighborhoodInvitation()` |  | ✅ | ✅ |  |
| `C_Housing.HouseFinderIgnoreNeighborhood(neighborhoodGuid)` |  | ✅ | ✅ |  |
| `C_Housing.HouseFinderRequestNeighborhoods()` |  | ✅ | ✅ |  |
| `C_Housing.HouseFinderRequestReservationAndPort(neighborhoodGuid, plotID)` |  | ✅ | ✅ |  |
| `C_Housing.IsHousingMarketCartFullRemoveEnabled()` | isHousingMarketCartFullRemoveEnabled | ✅ | ✅ |  |
| `C_Housing.IsHousingMarketEnabled()` | isHousingMarketEnabled | ✅ | ✅ |  |
| `C_Housing.IsHousingMarketShopEnabled()` | isHousingMarketShopEnabled | ✅ | ✅ |  |
| `C_Housing.IsHousingServiceEnabled()` | isAvailable | ✅ | ✅ |  |
| `C_Housing.IsInsideHouse()` | isInside | ✅ | ✅ |  |
| `C_Housing.IsInsideHouseOrPlot()` | isInside | ✅ | ✅ |  |
| `C_Housing.IsInsideOwnedHouse()` | isInsideOwnedHouse | ✅ | ✅ |  |
| `C_Housing.IsInsideOwnedHouseOrPlot()` | isInsideOwnedHouseOrPlot | ✅ | ✅ |  |
| `C_Housing.IsInsideOwnedPlot()` | isInside | ✅ | ✅ |  |
| `C_Housing.IsInsidePlot()` | isInside | ✅ | ✅ |  |
| `C_Housing.IsOnNeighborhoodMap()` | isOnNeighborhoodMap | ✅ | ✅ |  |
| `C_Housing.LeaveHouse()` |  | ✅ | ✅ |  |
| `C_Housing.OnCharterConfirmationAccepted()` |  | ✅ | ✅ |  |
| `C_Housing.OnCharterConfirmationClosed()` |  | ✅ | ✅ |  |
| `C_Housing.OnCreateCharterNeighborhoodClosed()` |  | ✅ | ✅ |  |
| `C_Housing.OnCreateGuildNeighborhoodClosed()` |  | ✅ | ✅ |  |
| `C_Housing.OnHouseFinderClickPlot(plotID)` |  | ✅ | ✅ |  |
| `C_Housing.OnRequestSignatureClicked()` |  | ✅ | ✅ |  |
| `C_Housing.OnSignCharterClicked(charterOwnerGUID)` |  | ✅ | ✅ |  |
| `C_Housing.RelinquishHouse(houseGuid)` |  | ✅ | ✅ |  |
| `C_Housing.RequestCurrentHouseInfo()` |  | ✅ | ✅ |  |
| `C_Housing.RequestHouseFinderNeighborhoodData(neighborhoodGuid, neighborhoodName)` |  | ✅ | ✅ |  |
| `C_Housing.RequestPlayerCharacterList()` |  | ✅ | ✅ |  |
| `C_Housing.ResetHouse(resetScope)` |  | ✅ | ✅ | restricted |
| `C_Housing.ReturnAfterVisitingHouse()` |  | ✅ | ✅ | restricted |
| `C_Housing.SaveHouseSettings(playerGUID, accessFlags)` |  | ✅ | ✅ |  |
| `C_Housing.SearchBNetFriendNeighborhoods(bnetName)` | isValidBnetFriend | ✅ | ✅ |  |
| `C_Housing.SearchBNetFriendNeighborhoodsByID(bnetID)` | isValidBnetFriend | ✅ | ✅ |  |
| `C_Housing.SetTrackedHouseGuid([trackedHouse])` |  | ✅ | ✅ |  |
| `C_Housing.StartTutorial()` |  | ✅ | ✅ |  |
| `C_Housing.TeleportHome(neighborhoodGUID, houseGUID, plotID)` |  | ✅ | ✅ | restricted |
| `C_Housing.TryRenameNeighborhood(neighborhoodName)` |  | ✅ | ✅ |  |
| `C_Housing.ValidateCreateGuildNeighborhoodSize()` |  | ✅ | ✅ |  |
| `C_Housing.ValidateNeighborhoodName(neighborhoodName)` |  | ✅ | ✅ |  |
| `C_Housing.VisitHouse(neighborhoodGUID, houseGUID, plotID)` |  | ✅ | ✅ | restricted |

### Signatures

#### C_Housing.AcceptNeighborhoodOwnership
```lua
C_Housing.AcceptNeighborhoodOwnership()
```

#### C_Housing.CanEditCharter
```lua
C_Housing.CanEditCharter() -> canEditCharter: bool
```

#### C_Housing.CanTakeReportScreenshot
```lua
C_Housing.CanTakeReportScreenshot(plotIndex: number) -> reason: InvalidPlotScreenshotReason
```
Flags: secret args only when untainted

#### C_Housing.CreateGuildNeighborhood
```lua
C_Housing.CreateGuildNeighborhood(neighborhoodName: cstring)
```
Flags: secret args only when untainted

#### C_Housing.CreateNeighborhoodCharter
```lua
C_Housing.CreateNeighborhoodCharter(neighborhoodName: cstring)
```
Flags: secret args only when untainted

#### C_Housing.DeclineNeighborhoodOwnership
```lua
C_Housing.DeclineNeighborhoodOwnership()
```

#### C_Housing.DoesFactionMatchNeighborhood
```lua
C_Housing.DoesFactionMatchNeighborhood(neighborhoodGUID: WOWGUID) -> factionMatches: bool
```
Flags: secret args only when untainted

#### C_Housing.EditNeighborhoodCharter
```lua
C_Housing.EditNeighborhoodCharter(neighborhoodName: cstring)
```
Flags: secret args only when untainted

#### C_Housing.GetCurrentHouseInfo
```lua
C_Housing.GetCurrentHouseInfo() -> houseInfo: HouseInfo?
```

#### C_Housing.GetCurrentHouseLevelFavor
```lua
C_Housing.GetCurrentHouseLevelFavor(houseGuid: WOWGUID)
```
Flags: secret args only when untainted

#### C_Housing.GetCurrentHouseRefundAmount
```lua
C_Housing.GetCurrentHouseRefundAmount() -> refundAmount: number
```

#### C_Housing.GetCurrentNeighborhoodGUID
```lua
C_Housing.GetCurrentNeighborhoodGUID() -> neighborhoodGUID: WOWGUID?
```

#### C_Housing.GetHouseLevelFavorForLevel
```lua
C_Housing.GetHouseLevelFavorForLevel(level: number) -> houseFavor: number
```
Flags: secret args only when untainted

#### C_Housing.GetHouseLevelRewardsForLevel
```lua
C_Housing.GetHouseLevelRewardsForLevel(level: number)
```
Flags: secret args only when untainted

#### C_Housing.GetHousingAccessFlags
```lua
C_Housing.GetHousingAccessFlags() -> accessFlags: HouseSettingFlags
```

#### C_Housing.GetMaxHouseLevel
```lua
C_Housing.GetMaxHouseLevel() -> level: number
```

#### C_Housing.GetNeighborhoodTextureSuffix
```lua
C_Housing.GetNeighborhoodTextureSuffix(neighborhoodGUID: WOWGUID) -> neighborhoodTextureSuffix: cstring
```
Flags: secret args only when untainted

#### C_Housing.GetOthersOwnedHouses
```lua
C_Housing.GetOthersOwnedHouses(playerGUID: WOWGUID?, bnetID: number?, isInPlayersGuild: bool)
```
Flags: secret args only when untainted

#### C_Housing.GetPlayerOwnedHouses
```lua
C_Housing.GetPlayerOwnedHouses()
```

#### C_Housing.GetTrackedHouseGuid
```lua
C_Housing.GetTrackedHouseGuid() -> trackedHouse: WOWGUID?
```

#### C_Housing.GetUIMapIDForNeighborhood
```lua
C_Housing.GetUIMapIDForNeighborhood(neighborhoodGuid: WOWGUID) -> uiMapID: number?
```
Flags: secret args only when untainted

#### C_Housing.GetVisitCooldownInfo
```lua
C_Housing.GetVisitCooldownInfo() -> spellCooldownInfo: SpellCooldownInfo
```

#### C_Housing.HasHousingExpansionAccess
```lua
C_Housing.HasHousingExpansionAccess() -> hasAccess: bool
```

#### C_Housing.HouseFinderDeclineNeighborhoodInvitation
```lua
C_Housing.HouseFinderDeclineNeighborhoodInvitation()
```

#### C_Housing.HouseFinderIgnoreNeighborhood
```lua
C_Housing.HouseFinderIgnoreNeighborhood(neighborhoodGuid: WOWGUID)
```
Flags: secret args only when untainted

#### C_Housing.HouseFinderRequestNeighborhoods
```lua
C_Housing.HouseFinderRequestNeighborhoods()
```

#### C_Housing.HouseFinderRequestReservationAndPort
```lua
C_Housing.HouseFinderRequestReservationAndPort(neighborhoodGuid: WOWGUID, plotID: number)
```
Flags: secret args only when untainted

#### C_Housing.IsHousingMarketCartFullRemoveEnabled
```lua
C_Housing.IsHousingMarketCartFullRemoveEnabled() -> isHousingMarketCartFullRemoveEnabled: bool
```

#### C_Housing.IsHousingMarketEnabled
```lua
C_Housing.IsHousingMarketEnabled() -> isHousingMarketEnabled: bool
```

#### C_Housing.IsHousingMarketShopEnabled
```lua
C_Housing.IsHousingMarketShopEnabled() -> isHousingMarketShopEnabled: bool
```

#### C_Housing.IsHousingServiceEnabled
```lua
C_Housing.IsHousingServiceEnabled() -> isAvailable: bool
```

#### C_Housing.IsInsideHouse
```lua
C_Housing.IsInsideHouse() -> isInside: bool
```

#### C_Housing.IsInsideHouseOrPlot
```lua
C_Housing.IsInsideHouseOrPlot() -> isInside: bool
```

#### C_Housing.IsInsideOwnedHouse
```lua
C_Housing.IsInsideOwnedHouse() -> isInsideOwnedHouse: bool
```

#### C_Housing.IsInsideOwnedHouseOrPlot
```lua
C_Housing.IsInsideOwnedHouseOrPlot() -> isInsideOwnedHouseOrPlot: bool
```

#### C_Housing.IsInsideOwnedPlot
```lua
C_Housing.IsInsideOwnedPlot() -> isInside: bool
```

#### C_Housing.IsInsidePlot
```lua
C_Housing.IsInsidePlot() -> isInside: bool
```

#### C_Housing.IsOnNeighborhoodMap
```lua
C_Housing.IsOnNeighborhoodMap() -> isOnNeighborhoodMap: bool
```

#### C_Housing.LeaveHouse
```lua
C_Housing.LeaveHouse()
```

#### C_Housing.OnCharterConfirmationAccepted
```lua
C_Housing.OnCharterConfirmationAccepted()
```

#### C_Housing.OnCharterConfirmationClosed
```lua
C_Housing.OnCharterConfirmationClosed()
```

#### C_Housing.OnCreateCharterNeighborhoodClosed
```lua
C_Housing.OnCreateCharterNeighborhoodClosed()
```

#### C_Housing.OnCreateGuildNeighborhoodClosed
```lua
C_Housing.OnCreateGuildNeighborhoodClosed()
```

#### C_Housing.OnHouseFinderClickPlot
```lua
C_Housing.OnHouseFinderClickPlot(plotID: number)
```
Flags: secret args only when untainted

#### C_Housing.OnRequestSignatureClicked
```lua
C_Housing.OnRequestSignatureClicked()
```

#### C_Housing.OnSignCharterClicked
```lua
C_Housing.OnSignCharterClicked(charterOwnerGUID: WOWGUID)
```
Flags: secret args only when untainted

#### C_Housing.RelinquishHouse
```lua
C_Housing.RelinquishHouse(houseGuid: WOWGUID)
```
Flags: secret args only when untainted

#### C_Housing.RequestCurrentHouseInfo
```lua
C_Housing.RequestCurrentHouseInfo()
```

#### C_Housing.RequestHouseFinderNeighborhoodData
```lua
C_Housing.RequestHouseFinderNeighborhoodData(neighborhoodGuid: WOWGUID, neighborhoodName: cstring)
```
Flags: secret args only when untainted

#### C_Housing.RequestPlayerCharacterList
```lua
C_Housing.RequestPlayerCharacterList()
```

#### C_Housing.ResetHouse
> Resets all contents of the house, based on the provided scope; API restricted to ensure this can't be triggered without the player getting ample notice and confirmation
```lua
C_Housing.ResetHouse(resetScope: HousingHouseScope)
```
Flags: restricted, secret args only when untainted

#### C_Housing.ReturnAfterVisitingHouse
```lua
C_Housing.ReturnAfterVisitingHouse()
```
Flags: restricted

#### C_Housing.SaveHouseSettings
```lua
C_Housing.SaveHouseSettings(playerGUID: WOWGUID, accessFlags: HouseSettingFlags)
```
Flags: secret args only when untainted

#### C_Housing.SearchBNetFriendNeighborhoods
```lua
C_Housing.SearchBNetFriendNeighborhoods(bnetName: cstring) -> isValidBnetFriend: bool
```
Flags: secret args only when untainted

#### C_Housing.SearchBNetFriendNeighborhoodsByID
```lua
C_Housing.SearchBNetFriendNeighborhoodsByID(bnetID: number) -> isValidBnetFriend: bool
```
Flags: secret args only when untainted

#### C_Housing.SetTrackedHouseGuid
```lua
C_Housing.SetTrackedHouseGuid(trackedHouse: WOWGUID?)
```
Flags: secret args only when untainted

#### C_Housing.StartTutorial
```lua
C_Housing.StartTutorial()
```

#### C_Housing.TeleportHome
```lua
C_Housing.TeleportHome(neighborhoodGUID: WOWGUID, houseGUID: WOWGUID, plotID: number)
```
Flags: restricted, secret args only when untainted

#### C_Housing.TryRenameNeighborhood
```lua
C_Housing.TryRenameNeighborhood(neighborhoodName: cstring)
```
Flags: secret args only when untainted

#### C_Housing.ValidateCreateGuildNeighborhoodSize
```lua
C_Housing.ValidateCreateGuildNeighborhoodSize()
```

#### C_Housing.ValidateNeighborhoodName
```lua
C_Housing.ValidateNeighborhoodName(neighborhoodName: cstring)
```
Flags: secret args only when untainted

#### C_Housing.VisitHouse
```lua
C_Housing.VisitHouse(neighborhoodGUID: WOWGUID, houseGUID: WOWGUID, plotID: number)
```
Flags: restricted, secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ADD_NEIGHBORHOOD_CHARTER_SIGNATURE` | signature | ✅ | ✅ |  |
| `B_NET_NEIGHBORHOOD_LIST_UPDATED` | result, neighborhoodInfos | ✅ | ✅ |  |
| `CLOSE_CHARTER_CONFIRMATION_UI` |  | ✅ | ✅ |  |
| `CLOSE_CREATE_CHARTER_NEIGHBORHOOD_UI` |  | ✅ | ✅ |  |
| `CLOSE_CREATE_GUILD_NEIGHBORHOOD_UI` |  | ✅ | ✅ |  |
| `CREATE_NEIGHBORHOOD_RESULT` | result, neighborhoodName | ✅ | ✅ |  |
| `CURRENT_HOUSE_INFO_RECIEVED` | houseInfo | ✅ | ✅ |  |
| `CURRENT_HOUSE_INFO_UPDATED` | houseInfo | ✅ | ✅ |  |
| `DECLINE_NEIGHBORHOOD_INVITATION_RESPONSE` | success | ✅ | ✅ |  |
| `FORCE_REFRESH_HOUSE_FINDER` |  | ✅ | ✅ |  |
| `HOUSE_FINDER_NEIGHBORHOOD_DATA_RECIEVED` | neighborhoodPlots | ✅ | ✅ |  |
| `HOUSE_INFO_UPDATED` |  | ✅ | ✅ |  |
| `HOUSE_LEVEL_CHANGED` | newHouseLevelInfo | ✅ | ✅ |  |
| `HOUSE_LEVEL_FAVOR_UPDATED` | houseLevelFavor | ✅ | ✅ |  |
| `HOUSE_PLOT_ENTERED` |  | ✅ | ✅ |  |
| `HOUSE_PLOT_EXITED` |  | ✅ | ✅ |  |
| `HOUSE_RESERVATION_RESPONSE_RECIEVED` | result | ✅ | ✅ |  |
| `HOUSE_RESET_COMPLETED` |  | ✅ | ✅ |  |
| `HOUSE_RESET_FAILED` | result | ✅ | ✅ |  |
| `HOUSING_MARKET_AVAILABILITY_UPDATED` |  | ✅ | ✅ |  |
| `HOUSING_SERVICES_AVAILABILITY_UPDATED` |  | ✅ | ✅ |  |
| `IGNORE_NEIGHBORHOOD_RESPONSE` | success, neighborhoodGuid | ✅ | ✅ |  |
| `MOVE_OUT_RESERVATION_UPDATED` |  | ✅ | ✅ |  |
| `NEIGHBORHOOD_GUILD_SIZE_VALIDATED` | approved | ✅ | ✅ |  |
| `NEIGHBORHOOD_LIST_UPDATED` | result, neighborhoodInfos | ✅ | ✅ |  |
| `NEIGHBORHOOD_NAME_VALIDATED` | approved | ✅ | ✅ |  |
| `NEW_HOUSING_ITEM_ACQUIRED` | itemType, itemName, icon | ✅ | ✅ |  |
| `OPEN_CHARTER_CONFIRMATION_UI` | neighborhoodName, locationName | ✅ | ✅ |  |
| `OPEN_CREATE_CHARTER_NEIGHBORHOOD_UI` | locationName | ✅ | ✅ |  |
| `OPEN_CREATE_GUILD_NEIGHBORHOOD_UI` | locationName | ✅ | ✅ |  |
| `OPEN_NEIGHBORHOOD_CHARTER` | neighborhoodInfo, signatures, requiredSignatures | ✅ | ✅ |  |
| `OPEN_NEIGHBORHOOD_CHARTER_SIGNATURE_REQUEST` | neighborhoodInfo | ✅ | ✅ |  |
| `PLAYER_CHARACTER_LIST_UPDATED` | characterInfos, ownerListIndex | ✅ | ✅ |  |
| `PLAYER_HOUSE_LIST_UPDATED` | houseInfos | ✅ | ✅ |  |
| `RECEIVED_HOUSE_LEVEL_REWARDS` | level, rewards | ✅ | ✅ |  |
| `REMOVE_NEIGHBORHOOD_CHARTER_SIGNATURE` | signature | ✅ | ✅ |  |
| `SHOW_NEIGHBORHOOD_OWNERSHIP_TRANSFER_DIALOG` | neighborhoodName, cosmeticOwnerName | ✅ | ✅ |  |
| `TRACKED_HOUSE_CHANGED` | trackedHouse | ✅ | ✅ |  |
| `VIEW_HOUSES_LIST_RECIEVED` | houseInfos | ✅ | ✅ |  |

## Tables (enums and structures)

### CreateNeighborhoodErrorType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | CreateNeighborhoodErrorType | = 0 |
| `Profanity` | CreateNeighborhoodErrorType | = 1 |
| `UndersizedGuild` | CreateNeighborhoodErrorType | = 2 |
| `OversizedGuild` | CreateNeighborhoodErrorType | = 3 |

### HousingItemToastType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Room` | HousingItemToastType | = 0 |
| `Fixture` | HousingItemToastType | = 1 |
| `Customization` | HousingItemToastType | = 2 |
| `Decor` | HousingItemToastType | = 3 |
| `HouseType` | HousingItemToastType | = 4 |

