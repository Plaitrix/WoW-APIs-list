# FrameAPIDressUpModel (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `Dress()` |  | ✅ | ✅ |  |
| `GetAutoDress()` | enabled | ✅ | ✅ |  |
| `GetItemTransmogInfo(inventorySlot)` | itemTransmogInfo | ✅ | ✅ |  |
| `GetItemTransmogInfoList()` | infoList | ✅ | ✅ |  |
| `GetObeyHideInTransmogFlag()` | enabled | ✅ | ✅ |  |
| `GetSheathed()` | sheathed | ✅ | ✅ |  |
| `GetUseTransmogChoices()` | enabled | ✅ | ✅ |  |
| `GetUseTransmogSkin()` | enabled | ✅ | ✅ |  |
| `IsGeoReady()` | ready | ✅ | ✅ |  |
| `IsSlotAllowed(slot)` | allowed | ✅ | ✅ |  |
| `IsSlotVisible(slot)` | visible | ✅ | ✅ |  |
| `SetAutoDress(enabled)` |  | ✅ | ✅ |  |
| `SetItemTransmogInfo(itemTransmogInfo, [inventorySlot], ignoreChildItems)` | result | ✅ | ✅ |  |
| `SetObeyHideInTransmogFlag(enabled)` |  | ✅ | ✅ |  |
| `SetSheathed(sheathed, hideWeapons)` |  | ✅ | ✅ |  |
| `SetUseTransmogChoices(enabled)` |  | ✅ | ✅ |  |
| `SetUseTransmogSkin(enabled)` |  | ✅ | ✅ |  |
| `TryOn(linkOrItemModifiedAppearanceID, [handSlotName], [spellEnchantID])` | result | ✅ | ✅ |  |
| `Undress()` |  | ✅ | ✅ |  |
| `UndressSlot(inventorySlot)` |  | ✅ | ✅ |  |

### Signatures

#### Dress
```lua
Dress()
```

#### GetAutoDress
```lua
GetAutoDress() -> enabled: bool
```

#### GetItemTransmogInfo
```lua
GetItemTransmogInfo(inventorySlot: luaIndex) -> itemTransmogInfo: ItemTransmogInfoMixin
```
Flags: secret args only when untainted

#### GetItemTransmogInfoList
```lua
GetItemTransmogInfoList() -> infoList: ItemTransmogInfo[]
```

#### GetObeyHideInTransmogFlag
```lua
GetObeyHideInTransmogFlag() -> enabled: bool
```

#### GetSheathed
```lua
GetSheathed() -> sheathed: bool
```

#### GetUseTransmogChoices
```lua
GetUseTransmogChoices() -> enabled: bool
```

#### GetUseTransmogSkin
```lua
GetUseTransmogSkin() -> enabled: bool
```

#### IsGeoReady
```lua
IsGeoReady() -> ready: bool
```

#### IsSlotAllowed
```lua
IsSlotAllowed(slot: luaIndex) -> allowed: bool
```
Flags: secret args only when untainted

#### IsSlotVisible
```lua
IsSlotVisible(slot: luaIndex) -> visible: bool
```
Flags: secret args only when untainted

#### SetAutoDress
```lua
SetAutoDress(enabled: bool)
```
Flags: secret args only when untainted

#### SetItemTransmogInfo
```lua
SetItemTransmogInfo(itemTransmogInfo: ItemTransmogInfoMixin, inventorySlot: luaIndex?, ignoreChildItems: bool) -> result: ItemTryOnReason
```
Flags: secret args only when untainted

#### SetObeyHideInTransmogFlag
```lua
SetObeyHideInTransmogFlag(enabled: bool)
```
Flags: secret args only when untainted

#### SetSheathed
```lua
SetSheathed(sheathed: bool, hideWeapons: bool)
```
Flags: secret args only when untainted

#### SetUseTransmogChoices
```lua
SetUseTransmogChoices(enabled: bool)
```
Flags: secret args only when untainted

#### SetUseTransmogSkin
```lua
SetUseTransmogSkin(enabled: bool)
```
Flags: secret args only when untainted

#### TryOn
```lua
TryOn(linkOrItemModifiedAppearanceID: IDOrLink, handSlotName: cstring?, spellEnchantID: number?) -> result: ItemTryOnReason?
```
Flags: secret args only when untainted

#### Undress
```lua
Undress()
```

#### UndressSlot
```lua
UndressSlot(inventorySlot: luaIndex)
```
Flags: secret args only when untainted

