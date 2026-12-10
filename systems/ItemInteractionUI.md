# ItemInteractionUI (`C_ItemInteraction`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_ItemInteraction.ClearPendingItem()` |  |  |
| `C_ItemInteraction.CloseUI()` |  |  |
| `C_ItemInteraction.GetChargeInfo()` | chargeInfo |  |
| `C_ItemInteraction.GetItemConversionCurrencyCost(item)` | conversionCost |  |
| `C_ItemInteraction.GetItemInteractionInfo()` | info |  |
| `C_ItemInteraction.GetItemInteractionSpellId()` | spellId |  |
| `C_ItemInteraction.InitializeFrame()` |  |  |
| `C_ItemInteraction.PerformItemInteraction()` |  | restricted |
| `C_ItemInteraction.Reset()` |  |  |
| `C_ItemInteraction.SetPendingItem([item])` | success |  |

### Signatures

#### C_ItemInteraction.ClearPendingItem
```lua
C_ItemInteraction.ClearPendingItem()
```

#### C_ItemInteraction.CloseUI
```lua
C_ItemInteraction.CloseUI()
```

#### C_ItemInteraction.GetChargeInfo
```lua
C_ItemInteraction.GetChargeInfo() -> chargeInfo: ItemInteractionChargeInfo
```

#### C_ItemInteraction.GetItemConversionCurrencyCost
```lua
C_ItemInteraction.GetItemConversionCurrencyCost(item: ItemLocationMixin) -> conversionCost: ConversionCurrencyCost
```
Flags: secret args only when untainted

#### C_ItemInteraction.GetItemInteractionInfo
```lua
C_ItemInteraction.GetItemInteractionInfo() -> info: ItemInteractionFrameInfo?
```

#### C_ItemInteraction.GetItemInteractionSpellId
```lua
C_ItemInteraction.GetItemInteractionSpellId() -> spellId: number
```

#### C_ItemInteraction.InitializeFrame
```lua
C_ItemInteraction.InitializeFrame()
```

#### C_ItemInteraction.PerformItemInteraction
```lua
C_ItemInteraction.PerformItemInteraction()
```
Flags: restricted

#### C_ItemInteraction.Reset
```lua
C_ItemInteraction.Reset()
```

#### C_ItemInteraction.SetPendingItem
```lua
C_ItemInteraction.SetPendingItem(item: ItemLocationMixin?) -> success: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `ITEM_INTERACTION_CHARGE_INFO_UPDATED` |  |  |
| `ITEM_INTERACTION_ITEM_SELECTION_UPDATED` | itemLocation |  |

## Tables (enums and structures)

### ConversionCurrencyCost (Structure)
| Field | Type | Notes |
|---|---|---|
| `currencyID` | number |  |
| `amount` | number |  |

### ItemInteractionChargeInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `newChargeAmount` | number |  |
| `rechargeRate` | number |  |
| `timeToNextCharge` | number |  |

### ItemInteractionFrameInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `textureKit` | textureKit |  |
| `openSoundKitID` | number |  |
| `closeSoundKitID` | number |  |
| `titleText` | string |  |
| `tutorialText` | string |  |
| `buttonText` | string |  |
| `interactionType` | UIItemInteractionType |  |
| `flags` | UIItemInteractionFlags |  |
| `description` | string? |  |
| `buttonTooltip` | string? |  |
| `confirmationDescription` | string? |  |
| `slotTooltip` | string? |  |
| `cost` | number? |  |
| `currencyTypeId` | number? |  |
| `dropInSlotSoundKitId` | number? |  |

