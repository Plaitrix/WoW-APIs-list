# HousingNeighborhoodUI (`C_HousingNeighborhood`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_HousingNeighborhood.CanReturnAfterVisitingHouse()` | canReturn | ✅ | ✅ |  |
| `C_HousingNeighborhood.CancelInviteToNeighborhood(playerName)` |  | ✅ | ✅ |  |
| `C_HousingNeighborhood.DemoteToResident(playerGUID)` |  | ✅ | ✅ |  |
| `C_HousingNeighborhood.GetCornerstoneHouseInfo()` | houseInfo | ✅ | ✅ |  |
| `C_HousingNeighborhood.GetCornerstoneNeighborhoodInfo()` | neighborhoodInfo | ✅ | ✅ |  |
| `C_HousingNeighborhood.GetCornerstonePurchaseMode()` | purchaseMode | ✅ | ✅ |  |
| `C_HousingNeighborhood.GetCurrentNeighborhoodTextureSuffix()` | neighborhoodTextureSuffix | ✅ | ✅ |  |
| `C_HousingNeighborhood.GetDiscountedMovePrice()` | movePrice | ✅ | ✅ |  |
| `C_HousingNeighborhood.GetMoveCooldownTime()` | movecooldownTime | ✅ | ✅ |  |
| `C_HousingNeighborhood.GetNeighborhoodMapData()` | neighborhoodPlots | ✅ | ✅ |  |
| `C_HousingNeighborhood.GetNeighborhoodName()` | neighborhoodName | ✅ | ✅ |  |
| `C_HousingNeighborhood.GetNeighborhoodPlotName(plotIndex)` | neighborhoodName | ✅ | ✅ |  |
| `C_HousingNeighborhood.GetPreviousHouseIdentifier()` | previousHouseIdentifier | ✅ | ✅ |  |
| `C_HousingNeighborhood.HasPermissionToPurchase()` | cantPurchaseReason | ✅ | ✅ |  |
| `C_HousingNeighborhood.InvitePlayerToNeighborhood(playerName)` |  | ✅ | ✅ |  |
| `C_HousingNeighborhood.IsNeighborhoodManager()` | isManager | ✅ | ✅ |  |
| `C_HousingNeighborhood.IsNeighborhoodOwner()` | isOwner | ✅ | ✅ |  |
| `C_HousingNeighborhood.IsPlayerInOtherPlayersPlot()` | isInUnownedPlot | ✅ | ✅ |  |
| `C_HousingNeighborhood.IsPlotAvailableForPurchase()` | isAvailable | ✅ | ✅ |  |
| `C_HousingNeighborhood.IsPlotOwnedByPlayer()` | isPlayerOwned | ✅ | ✅ |  |
| `C_HousingNeighborhood.OnBulletinBoardClosed()` |  | ✅ | ✅ |  |
| `C_HousingNeighborhood.OnCornerstoneClosed()` |  | ✅ | ✅ |  |
| `C_HousingNeighborhood.PromoteToManager(playerGUID)` |  | ✅ | ✅ |  |
| `C_HousingNeighborhood.RequestNeighborhoodInfo()` |  | ✅ | ✅ |  |
| `C_HousingNeighborhood.RequestNeighborhoodRoster()` |  | ✅ | ✅ |  |
| `C_HousingNeighborhood.RequestPendingNeighborhoodInvites()` |  | ✅ | ✅ |  |
| `C_HousingNeighborhood.TransferNeighborhoodOwnership(playerGUID)` |  | ✅ | ✅ |  |
| `C_HousingNeighborhood.TryEvictPlayer(plotID)` |  | ✅ | ✅ |  |
| `C_HousingNeighborhood.TryMoveHouse()` |  | ✅ | ✅ |  |
| `C_HousingNeighborhood.TryPurchasePlot()` |  | ✅ | ✅ |  |

### Signatures

#### C_HousingNeighborhood.CanReturnAfterVisitingHouse
```lua
C_HousingNeighborhood.CanReturnAfterVisitingHouse() -> canReturn: bool
```

#### C_HousingNeighborhood.CancelInviteToNeighborhood
> Only available when interacting with a bulletin board game object
```lua
C_HousingNeighborhood.CancelInviteToNeighborhood(playerName: cstring)
```
Flags: secret args only when untainted

#### C_HousingNeighborhood.DemoteToResident
> Only available when interacting with a bulletin board game object
```lua
C_HousingNeighborhood.DemoteToResident(playerGUID: WOWGUID)
```
Flags: secret args only when untainted

#### C_HousingNeighborhood.GetCornerstoneHouseInfo
> Only available when interacting with a cornerstone game object
```lua
C_HousingNeighborhood.GetCornerstoneHouseInfo() -> houseInfo: HouseInfo
```

#### C_HousingNeighborhood.GetCornerstoneNeighborhoodInfo
> Only available when interacting with a cornerstone game object
```lua
C_HousingNeighborhood.GetCornerstoneNeighborhoodInfo() -> neighborhoodInfo: NeighborhoodInfo
```

#### C_HousingNeighborhood.GetCornerstonePurchaseMode
> Only available when interacting with a cornerstone game object
```lua
C_HousingNeighborhood.GetCornerstonePurchaseMode() -> purchaseMode: CornerstonePurchaseMode
```

#### C_HousingNeighborhood.GetCurrentNeighborhoodTextureSuffix
```lua
C_HousingNeighborhood.GetCurrentNeighborhoodTextureSuffix() -> neighborhoodTextureSuffix: cstring
```

#### C_HousingNeighborhood.GetDiscountedMovePrice
> Only available when interacting with a cornerstone game object
```lua
C_HousingNeighborhood.GetDiscountedMovePrice() -> movePrice: number
```

#### C_HousingNeighborhood.GetMoveCooldownTime
> Only available when interacting with a cornerstone game object
```lua
C_HousingNeighborhood.GetMoveCooldownTime() -> movecooldownTime: number
```

#### C_HousingNeighborhood.GetNeighborhoodMapData
```lua
C_HousingNeighborhood.GetNeighborhoodMapData() -> neighborhoodPlots: NeighborhoodPlotMapInfo[]
```

#### C_HousingNeighborhood.GetNeighborhoodName
```lua
C_HousingNeighborhood.GetNeighborhoodName() -> neighborhoodName: string
```

#### C_HousingNeighborhood.GetNeighborhoodPlotName
```lua
C_HousingNeighborhood.GetNeighborhoodPlotName(plotIndex: number) -> neighborhoodName: string
```
Flags: secret args only when untainted

#### C_HousingNeighborhood.GetPreviousHouseIdentifier
> Only available when interacting with a cornerstone game object
```lua
C_HousingNeighborhood.GetPreviousHouseIdentifier() -> previousHouseIdentifier: string
```

#### C_HousingNeighborhood.HasPermissionToPurchase
> Only available when interacting with a cornerstone game object
```lua
C_HousingNeighborhood.HasPermissionToPurchase() -> cantPurchaseReason: PurchaseHouseDisabledReason
```

#### C_HousingNeighborhood.InvitePlayerToNeighborhood
> Only available when interacting with a bulletin board game object
```lua
C_HousingNeighborhood.InvitePlayerToNeighborhood(playerName: cstring)
```
Flags: secret args only when untainted

#### C_HousingNeighborhood.IsNeighborhoodManager
```lua
C_HousingNeighborhood.IsNeighborhoodManager() -> isManager: bool
```

#### C_HousingNeighborhood.IsNeighborhoodOwner
```lua
C_HousingNeighborhood.IsNeighborhoodOwner() -> isOwner: bool
```

#### C_HousingNeighborhood.IsPlayerInOtherPlayersPlot
> This returns true if the player is in a plot that is owned by another player
```lua
C_HousingNeighborhood.IsPlayerInOtherPlayersPlot() -> isInUnownedPlot: bool
```

#### C_HousingNeighborhood.IsPlotAvailableForPurchase
> Only available when interacting with a cornerstone game object
```lua
C_HousingNeighborhood.IsPlotAvailableForPurchase() -> isAvailable: bool
```

#### C_HousingNeighborhood.IsPlotOwnedByPlayer
> Only available when interacting with a cornerstone game object
```lua
C_HousingNeighborhood.IsPlotOwnedByPlayer() -> isPlayerOwned: bool
```

#### C_HousingNeighborhood.OnBulletinBoardClosed
```lua
C_HousingNeighborhood.OnBulletinBoardClosed()
```

#### C_HousingNeighborhood.OnCornerstoneClosed
```lua
C_HousingNeighborhood.OnCornerstoneClosed()
```

#### C_HousingNeighborhood.PromoteToManager
> Only available when interacting with a bulletin board game object
```lua
C_HousingNeighborhood.PromoteToManager(playerGUID: WOWGUID)
```
Flags: secret args only when untainted

#### C_HousingNeighborhood.RequestNeighborhoodInfo
```lua
C_HousingNeighborhood.RequestNeighborhoodInfo()
```

#### C_HousingNeighborhood.RequestNeighborhoodRoster
> Only available when interacting with a bulletin board game object
```lua
C_HousingNeighborhood.RequestNeighborhoodRoster()
```

#### C_HousingNeighborhood.RequestPendingNeighborhoodInvites
> Only available when interacting with a bulletin board game object
```lua
C_HousingNeighborhood.RequestPendingNeighborhoodInvites()
```

#### C_HousingNeighborhood.TransferNeighborhoodOwnership
> Only available when interacting with a bulletin board game object
```lua
C_HousingNeighborhood.TransferNeighborhoodOwnership(playerGUID: WOWGUID)
```
Flags: secret args only when untainted

#### C_HousingNeighborhood.TryEvictPlayer
> Only available when interacting with a bulletin board game object
```lua
C_HousingNeighborhood.TryEvictPlayer(plotID: number)
```
Flags: secret args only when untainted

#### C_HousingNeighborhood.TryMoveHouse
> Only available when interacting with a cornerstone game object
```lua
C_HousingNeighborhood.TryMoveHouse()
```

#### C_HousingNeighborhood.TryPurchasePlot
> Only available when interacting with a cornerstone game object
```lua
C_HousingNeighborhood.TryPurchasePlot()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `CANCEL_NEIGHBORHOOD_INVITE_RESPONSE` | result, playerName | ✅ | ✅ |  |
| `CLOSE_PLOT_CORNERSTONE` |  | ✅ | ✅ |  |
| `NEIGHBORHOOD_INFO_UPDATED` | neighborhoodInfo | ✅ | ✅ |  |
| `NEIGHBORHOOD_INVITE_RESPONSE` | result | ✅ | ✅ |  |
| `NEIGHBORHOOD_MAP_DATA_UPDATED` |  | ✅ | ✅ | unique |
| `NEIGHBORHOOD_NAME_UPDATED` | neighborhoodGuid, neighborhoodName | ✅ | ✅ | unique |
| `OPEN_PLOT_CORNERSTONE` |  | ✅ | ✅ |  |
| `PENDING_NEIGHBORHOOD_INVITES_RECIEVED` | result, pendingInviteList | ✅ | ✅ |  |
| `PURCHASE_PLOT_RESULT` | result | ✅ | ✅ |  |
| `SHOW_PLAYER_EVICTED_DIALOG` |  | ✅ | ✅ |  |
| `UPDATE_BULLETIN_BOARD_MEMBER_TYPE` | player, residentType | ✅ | ✅ |  |
| `UPDATE_BULLETIN_BOARD_ROSTER` | neighborhoodInfo, rosterMemberList | ✅ | ✅ |  |
| `UPDATE_BULLETIN_BOARD_ROSTER_STATUSES` | rosterMemberList | ✅ | ✅ |  |

## Tables (enums and structures)

### CornerstonePurchaseMode (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Basic` | CornerstonePurchaseMode | = 0 |
| `Import` | CornerstonePurchaseMode | = 1 |
| `Move` | CornerstonePurchaseMode | = 2 |

