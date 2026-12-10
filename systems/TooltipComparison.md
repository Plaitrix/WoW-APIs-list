# TooltipComparison (`C_TooltipComparison`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_TooltipComparison.CompareItem(comparisonItem, tooltip, [anchorFrame])` |  | protected |
| `C_TooltipComparison.GetItemComparisonDelta(comparisonItem, equippedItem, [pairedItem], [addPairedStats])` | lines |  |
| `C_TooltipComparison.GetItemComparisonInfo(comparisonItem)` | info |  |

### Signatures

#### C_TooltipComparison.CompareItem
```lua
C_TooltipComparison.CompareItem(comparisonItem: TooltipComparisonItem, tooltip: Tooltip, anchorFrame: SimpleFrame?)
```
Flags: protected, secret args only when untainted

#### C_TooltipComparison.GetItemComparisonDelta
```lua
C_TooltipComparison.GetItemComparisonDelta(comparisonItem: TooltipComparisonItem, equippedItem: TooltipComparisonItem, pairedItem: TooltipComparisonItem?, addPairedStats: bool?) -> lines: string[]
```
Flags: secret args only when untainted

#### C_TooltipComparison.GetItemComparisonInfo
```lua
C_TooltipComparison.GetItemComparisonInfo(comparisonItem: TooltipComparisonItem) -> info: TooltipItemComparisonInfo
```
Flags: secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `TOOLTIP_SHOW_ITEM_COMPARISON` | comparisonItem, tooltip, anchorFrame | callback |

## Tables (enums and structures)

### TooltipComparisonMethod (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Single` | TooltipComparisonMethod | = 0 |
| `WithBothHands` | TooltipComparisonMethod | = 1 |
| `WithBagMainHandItem` | TooltipComparisonMethod | = 2 |
| `WithBagOffHandItem` | TooltipComparisonMethod | = 3 |

### TooltipItemComparisonInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `method` | TooltipComparisonMethod | default Single |
| `item` | TooltipComparisonItem |  |
| `additionalItems` | TooltipComparisonItem[] |  |

