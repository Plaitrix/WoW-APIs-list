# GameCursor (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `ClearCursor()` |  | ✅ | ✅ |  |
| `ClearCursorHoveredItem()` |  | ✅ | ✅ |  |
| `CursorHasItem()` | result | ✅ | ✅ |  |
| `CursorHasMacro()` | result | ✅ | ✅ |  |
| `CursorHasMoney()` | result | ✅ | ✅ |  |
| `CursorHasSpell()` | result | ✅ | ✅ |  |
| `DeleteCursorItem()` |  | ✅ | ✅ | restricted |
| `DropCursorMoney()` |  | ✅ | ✅ | restricted |
| `EquipCursorItem(slot)` |  | ✅ | ✅ |  |
| `GetCursorInfo()` |  | ✅ | ✅ |  |
| `GetCursorMoney()` | amount | ✅ | ✅ |  |
| `PickupPlayerMoney(amount)` |  | ✅ | ✅ | restricted |
| `ResetCursor()` |  | ✅ | ✅ |  |
| `SellCursorItem()` |  | ✅ | ✅ |  |
| `SetCursor([name])` | result | ✅ | ✅ |  |
| `SetCursorByMode(mode)` | result | ✅ | ✅ |  |
| `SetCursorHoveredItem(item)` |  | ✅ | ✅ |  |
| `SetCursorHoveredItemTradeItem(enabled)` |  | ✅ | ✅ |  |
| `SetCursorVirtualItem(itemInfo, cursorType)` |  | ✅ | ✅ |  |

### Signatures

#### ClearCursor
```lua
ClearCursor()
```

#### ClearCursorHoveredItem
```lua
ClearCursorHoveredItem()
```

#### CursorHasItem
```lua
CursorHasItem() -> result: bool
```

#### CursorHasMacro
```lua
CursorHasMacro() -> result: bool
```

#### CursorHasMoney
```lua
CursorHasMoney() -> result: bool
```

#### CursorHasSpell
```lua
CursorHasSpell() -> result: bool
```

#### DeleteCursorItem
```lua
DeleteCursorItem()
```
Flags: restricted

#### DropCursorMoney
```lua
DropCursorMoney()
```
Flags: restricted

#### EquipCursorItem
```lua
EquipCursorItem(slot: luaIndex)
```
Flags: secret args only when untainted

#### GetCursorInfo
```lua
GetCursorInfo()
```

#### GetCursorMoney
```lua
GetCursorMoney() -> amount: number
```

#### PickupPlayerMoney
```lua
PickupPlayerMoney(amount: WOWMONEY)
```
Flags: restricted, secret args only when untainted

#### ResetCursor
```lua
ResetCursor()
```

#### SellCursorItem
```lua
SellCursorItem()
```

#### SetCursor
```lua
SetCursor(name: cstring?) -> result: bool
```
Flags: secret args only when untainted

#### SetCursorByMode
```lua
SetCursorByMode(mode: Cursormode) -> result: bool
```
Flags: secret args only when untainted

#### SetCursorHoveredItem
```lua
SetCursorHoveredItem(item: ItemLocationMixin)
```
Flags: secret args only when untainted

#### SetCursorHoveredItemTradeItem
```lua
SetCursorHoveredItemTradeItem(enabled: bool)
```
Flags: secret args only when untainted

#### SetCursorVirtualItem
```lua
SetCursorVirtualItem(itemInfo: ItemInfo, cursorType: UICursorType)
```
Flags: secret args only when untainted

