# NewItems (`C_NewItems`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_NewItems.ClearAll()` |  |  |
| `C_NewItems.IsNewItem(containerIndex, slotIndex)` | isNew |  |
| `C_NewItems.RemoveNewItem(containerIndex, slotIndex)` |  |  |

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

