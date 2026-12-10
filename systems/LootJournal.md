# LootJournal (`C_LootJournal`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_LootJournal.GetItemSetItems(setID)` | items | ✅ | ✅ |  |
| `C_LootJournal.GetItemSets([classID], [specID])` | itemSets | ✅ | ✅ |  |

### Signatures

#### C_LootJournal.GetItemSetItems
```lua
C_LootJournal.GetItemSetItems(setID: number) -> items: LootJournalItemInfo[]
```
Flags: secret args only when untainted

#### C_LootJournal.GetItemSets
```lua
C_LootJournal.GetItemSets(classID: number?, specID: number?) -> itemSets: LootJournalItemSetInfo[]
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `LOOT_JOURNAL_ITEM_UPDATE` |  | ✅ | ✅ | unique |

## Tables (enums and structures)

### LootJournalItemInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `itemID` | number |  |
| `icon` | fileID |  |
| `invType` | luaIndex |  |

### LootJournalItemSetInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `setID` | number |  |
| `itemLevel` | number |  |
| `name` | cstring |  |

