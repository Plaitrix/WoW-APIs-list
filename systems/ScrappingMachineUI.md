# ScrappingMachineUI (`C_ScrappingMachineUI`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ScrappingMachineUI.CloseScrappingMachine()` |  | ✅ | ✅ |  |
| `C_ScrappingMachineUI.DropPendingScrapItemFromCursor(index)` |  | ✅ | ✅ |  |
| `C_ScrappingMachineUI.GetCurrentPendingScrapItemLocationByIndex(index)` | itemLoc | ✅ | ✅ |  |
| `C_ScrappingMachineUI.GetScrapSpellID()` | spellID | ✅ | ✅ |  |
| `C_ScrappingMachineUI.GetScrappingMachineName()` | name | ✅ | ✅ |  |
| `C_ScrappingMachineUI.HasScrappableItems()` | hasScrappableItems | ✅ | ✅ |  |
| `C_ScrappingMachineUI.RemoveAllScrapItems()` |  | ✅ | ✅ |  |
| `C_ScrappingMachineUI.RemoveCurrentScrappingItem()` |  | ✅ | ✅ |  |
| `C_ScrappingMachineUI.RemoveItemToScrap(index)` |  | ✅ | ✅ |  |
| `C_ScrappingMachineUI.ScrapItems()` |  | ✅ | ✅ |  |
| `C_ScrappingMachineUI.ValidateScrappingList()` |  | ✅ | ✅ |  |

### Signatures

#### C_ScrappingMachineUI.CloseScrappingMachine
```lua
C_ScrappingMachineUI.CloseScrappingMachine()
```

#### C_ScrappingMachineUI.DropPendingScrapItemFromCursor
```lua
C_ScrappingMachineUI.DropPendingScrapItemFromCursor(index: number)
```
Flags: secret args only when untainted

#### C_ScrappingMachineUI.GetCurrentPendingScrapItemLocationByIndex
```lua
C_ScrappingMachineUI.GetCurrentPendingScrapItemLocationByIndex(index: number) -> itemLoc: ItemLocationMixin
```
Flags: secret args only when untainted

#### C_ScrappingMachineUI.GetScrapSpellID
```lua
C_ScrappingMachineUI.GetScrapSpellID() -> spellID: number
```

#### C_ScrappingMachineUI.GetScrappingMachineName
```lua
C_ScrappingMachineUI.GetScrappingMachineName() -> name: string
```

#### C_ScrappingMachineUI.HasScrappableItems
```lua
C_ScrappingMachineUI.HasScrappableItems() -> hasScrappableItems: bool
```

#### C_ScrappingMachineUI.RemoveAllScrapItems
```lua
C_ScrappingMachineUI.RemoveAllScrapItems()
```

#### C_ScrappingMachineUI.RemoveCurrentScrappingItem
```lua
C_ScrappingMachineUI.RemoveCurrentScrappingItem()
```

#### C_ScrappingMachineUI.RemoveItemToScrap
```lua
C_ScrappingMachineUI.RemoveItemToScrap(index: number)
```
Flags: secret args only when untainted

#### C_ScrappingMachineUI.ScrapItems
```lua
C_ScrappingMachineUI.ScrapItems()
```

#### C_ScrappingMachineUI.ValidateScrappingList
```lua
C_ScrappingMachineUI.ValidateScrappingList()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `SCRAPPING_MACHINE_ITEM_ADDED` | index | ✅ | ✅ |  |
| `SCRAPPING_MACHINE_ITEM_REMOVED` | index | ✅ | ✅ |  |
| `SCRAPPING_MACHINE_PENDING_ITEM_CHANGED` |  | ✅ | ✅ |  |
| `SCRAPPING_MACHINE_SCRAPPING_FINISHED` |  | ✅ | ✅ |  |

