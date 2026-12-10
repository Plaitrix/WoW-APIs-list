# TooltipComparison (`C_TooltipComparison`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_TooltipComparison.CompareItem(comparisonItem, tooltip, [anchorFrame])` |  | ✅ | ✅ | protected |
| `C_TooltipComparison.GetItemComparisonDelta(comparisonItem, equippedItem, [pairedItem], [addPairedStats])` | lines | ✅ | ✅ |  |
| `C_TooltipComparison.GetItemComparisonInfo(comparisonItem)` | info | ✅ | ✅ |  |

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

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `TOOLTIP_SHOW_ITEM_COMPARISON` | comparisonItem, tooltip, anchorFrame | ✅ | ✅ | callback |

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

