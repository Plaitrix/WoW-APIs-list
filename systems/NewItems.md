# NewItems (`C_NewItems`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_NewItems.ClearAll()` |  | ✅ | ✅ |  |
| `C_NewItems.IsNewItem(containerIndex, slotIndex)` | isNew | ✅ | ✅ |  |
| `C_NewItems.RemoveNewItem(containerIndex, slotIndex)` |  | ✅ | ✅ |  |

### Signatures

#### C_NewItems.ClearAll
```lua
C_NewItems.ClearAll()
```

#### C_NewItems.IsNewItem
```lua
C_NewItems.IsNewItem(containerIndex: BagIndex, slotIndex: luaIndex) -> isNew: bool
```
Flags: secret args only when untainted

#### C_NewItems.RemoveNewItem
```lua
C_NewItems.RemoveNewItem(containerIndex: BagIndex, slotIndex: luaIndex)
```
Flags: secret args only when untainted

