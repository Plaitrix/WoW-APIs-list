# Cursor (`C_Cursor`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Cursor.GetCursorItem()` | item | ✅ | ✅ |  |

### Signatures

#### C_Cursor.GetCursorItem
```lua
C_Cursor.GetCursorItem() -> item: ItemLocationMixin
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `BATTLE_PET_CURSOR_CLEAR` |  | ✅ | ✅ |  |
| `CURSOR_CHANGED` | isDefault, newCursorType, oldCursorType, oldCursorVirtualID | ✅ | ✅ |  |
| `MOUNT_CURSOR_CLEAR` |  | ✅ | ✅ |  |
| `WORLD_CURSOR_TOOLTIP_UPDATE` | anchorType | ✅ | ✅ |  |

