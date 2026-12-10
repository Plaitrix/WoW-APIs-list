# FrameAPIModelSceneFrameActor (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `AttachToMount(rider, animation, [spellKitVisualID])` | success | ✅ | ✅ |  |
| `CalculateMountScale(rider)` | scale | ✅ | ✅ |  |
| `DetachFromMount(rider)` | success | ✅ | ✅ |  |
| `Dress()` |  | ✅ | ✅ |  |
| `DressPlayerSlot(invSlot)` |  | ✅ | ✅ |  |
| `GetAutoDress()` | autoDress | ✅ | ✅ |  |
| `GetItemTransmogInfo(inventorySlots)` | itemTransmogInfo | ✅ | ✅ |  |
| `GetItemTransmogInfoList()` | infoList | ✅ | ✅ |  |
| `GetObeyHideInTransmogFlag()` | obey | ✅ | ✅ |  |
| `GetPaused()` | paused, globalPaused | ✅ | ✅ |  |
| `GetSheathed()` | sheathed | ✅ | ✅ |  |
| `GetUseTransmogChoices()` | use | ✅ | ✅ |  |
| `GetUseTransmogSkin()` | use | ✅ | ✅ |  |
| `IsGeoReady()` | isReady | ✅ | ✅ |  |
| `IsSlotAllowed(inventorySlots)` | allowed | ✅ | ✅ |  |
| `IsSlotVisible(inventorySlots)` | visible | ✅ | ✅ |  |
| `ReleaseFrontEndCharacterDisplays()` | success | ✅ | ✅ |  |
| `ResetNextHandSlot()` |  | ✅ | ✅ |  |
| `SetAutoDress(autoDress)` |  | ✅ | ✅ |  |
| `SetFrontEndLobbyModelFromDefaultCharacterDisplay(characterIndex)` | success | ✅ | ✅ |  |
| `SetItemTransmogInfo(transmogInfo, [inventorySlots], ignoreChildItems)` | result | ✅ | ✅ |  |
| `SetModelByHyperlink(link)` | success | ✅ | ✅ |  |
| `SetObeyHideInTransmogFlag(obey)` |  | ✅ | ✅ |  |
| `SetPaused(paused, affectsGlobalPause)` |  | ✅ | ✅ |  |
| `SetSheathed(sheathed, hidden)` |  | ✅ | ✅ |  |
| `SetSheathedCategory(inventorySlots, category)` |  | ✅ | ✅ |  |
| `SetUseTransmogChoices(use)` |  | ✅ | ✅ |  |
| `SetUseTransmogSkin(use)` |  | ✅ | ✅ |  |
| `Undress(includeWeapons)` |  | ✅ | ✅ |  |
| `UndressSlot(inventorySlots)` |  | ✅ | ✅ |  |
| `UseUnitSheatheCategory(useCategory)` |  | ✅ | ✅ |  |

### Signatures

#### AttachToMount
```lua
AttachToMount(rider: ModelSceneFrameActor, animation: AnimationDataEnum, spellKitVisualID: number?) -> success: bool
```
Flags: secret args only when untainted

#### CalculateMountScale
```lua
CalculateMountScale(rider: ModelSceneFrameActor) -> scale: number
```
Flags: secret args only when untainted

#### DetachFromMount
```lua
DetachFromMount(rider: ModelSceneFrameActor) -> success: bool
```
Flags: secret args only when untainted

#### Dress
```lua
Dress()
```

#### DressPlayerSlot
```lua
DressPlayerSlot(invSlot: luaIndex)
```
Flags: secret args only when untainted

#### GetAutoDress
```lua
GetAutoDress() -> autoDress: bool
```

#### GetItemTransmogInfo
```lua
GetItemTransmogInfo(inventorySlots: number) -> itemTransmogInfo: ItemTransmogInfoMixin?
```
Flags: secret args only when untainted

#### GetItemTransmogInfoList
```lua
GetItemTransmogInfoList() -> infoList: ItemTransmogInfo[]
```

#### GetObeyHideInTransmogFlag
```lua
GetObeyHideInTransmogFlag() -> obey: bool
```

#### GetPaused
```lua
GetPaused() -> paused: bool, globalPaused: bool
```

#### GetSheathed
```lua
GetSheathed() -> sheathed: bool
```

#### GetUseTransmogChoices
```lua
GetUseTransmogChoices() -> use: bool
```

#### GetUseTransmogSkin
```lua
GetUseTransmogSkin() -> use: bool
```

#### IsGeoReady
```lua
IsGeoReady() -> isReady: bool
```

#### IsSlotAllowed
```lua
IsSlotAllowed(inventorySlots: number) -> allowed: bool
```
Flags: secret args only when untainted

#### IsSlotVisible
```lua
IsSlotVisible(inventorySlots: number) -> visible: bool
```
Flags: secret args only when untainted

#### ReleaseFrontEndCharacterDisplays
```lua
ReleaseFrontEndCharacterDisplays() -> success: bool
```

#### ResetNextHandSlot
```lua
ResetNextHandSlot()
```

#### SetAutoDress
```lua
SetAutoDress(autoDress: bool)
```
Flags: secret args only when untainted

#### SetFrontEndLobbyModelFromDefaultCharacterDisplay
```lua
SetFrontEndLobbyModelFromDefaultCharacterDisplay(characterIndex: number) -> success: bool
```
Flags: secret args only when untainted

#### SetItemTransmogInfo
```lua
SetItemTransmogInfo(transmogInfo: ItemTransmogInfoMixin, inventorySlots: number?, ignoreChildItems: bool) -> result: ItemTryOnReason
```
Flags: secret args only when untainted

#### SetModelByHyperlink
```lua
SetModelByHyperlink(link: cstring) -> success: bool
```
Flags: secret args only when untainted

#### SetObeyHideInTransmogFlag
```lua
SetObeyHideInTransmogFlag(obey: bool)
```
Flags: secret args only when untainted

#### SetPaused
```lua
SetPaused(paused: bool, affectsGlobalPause: bool)
```
Flags: secret args only when untainted

#### SetSheathed
```lua
SetSheathed(sheathed: bool, hidden: bool)
```
Flags: secret args only when untainted

#### SetSheathedCategory
```lua
SetSheathedCategory(inventorySlots: number, category: TransmogOutfitSlotOptionSheatheCategory)
```
Flags: secret args only when untainted

#### SetUseTransmogChoices
```lua
SetUseTransmogChoices(use: bool)
```
Flags: secret args only when untainted

#### SetUseTransmogSkin
```lua
SetUseTransmogSkin(use: bool)
```
Flags: secret args only when untainted

#### Undress
```lua
Undress(includeWeapons: bool)
```
Flags: secret args only when untainted

#### UndressSlot
```lua
UndressSlot(inventorySlots: number)
```
Flags: secret args only when untainted

#### UseUnitSheatheCategory
```lua
UseUnitSheatheCategory(useCategory: bool)
```
Flags: secret args only when untainted

