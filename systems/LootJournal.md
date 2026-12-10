# LootJournal (`C_LootJournal`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes
- **Forever full check (2026-12-10):** 2 functions, 1 events, 2 tables. Identical to Retail.

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_LootJournal.GetItemSetItems(setID)` | items |  |
| `C_LootJournal.GetItemSets([classID], [specID])` | itemSets |  |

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

| Event | Payload | Notes |
|---|---|---|
| `LOOT_JOURNAL_ITEM_UPDATE` |  | unique |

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

