# WorldLootObject (`C_WorldLootObject`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_WorldLootObject.DoesSlotMatchInventoryType(slot, inventoryType)` | matches | ✅ | ✅ |  |
| `C_WorldLootObject.GetWorldLootObjectDistanceSquared(unitToken)` | distanceSquared | ✅ | ✅ |  |
| `C_WorldLootObject.GetWorldLootObjectInfo(unitToken)` | info | ✅ | ✅ |  |
| `C_WorldLootObject.GetWorldLootObjectInfoByGUID(objectGUID)` | info | ✅ | ✅ |  |
| `C_WorldLootObject.IsWorldLootObject(unitToken)` | isWorldLootObject | ✅ | ✅ |  |
| `C_WorldLootObject.IsWorldLootObjectByGUID(guid)` | isWorldLootObject | ✅ | ✅ |  |
| `C_WorldLootObject.IsWorldLootObjectInRange(unitToken)` | isWorldLootObjectInRange | ✅ | ✅ |  |
| `C_WorldLootObject.OnWorldLootObjectClick(unitToken, isLeftClick)` |  | ✅ | ✅ |  |

### Signatures

#### C_WorldLootObject.DoesSlotMatchInventoryType
```lua
C_WorldLootObject.DoesSlotMatchInventoryType(slot: number, inventoryType: InventoryType) -> matches: bool
```
Flags: secret args only when untainted

#### C_WorldLootObject.GetWorldLootObjectDistanceSquared
```lua
C_WorldLootObject.GetWorldLootObjectDistanceSquared(unitToken: UnitToken) -> distanceSquared: number?
```
Flags: secret args only when untainted

#### C_WorldLootObject.GetWorldLootObjectInfo
```lua
C_WorldLootObject.GetWorldLootObjectInfo(unitToken: UnitToken) -> info: WorldLootObjectInfo
```
Flags: secret args only when untainted

#### C_WorldLootObject.GetWorldLootObjectInfoByGUID
```lua
C_WorldLootObject.GetWorldLootObjectInfoByGUID(objectGUID: WOWGUID) -> info: WorldLootObjectInfo
```
Flags: secret args only when untainted

#### C_WorldLootObject.IsWorldLootObject
```lua
C_WorldLootObject.IsWorldLootObject(unitToken: UnitToken) -> isWorldLootObject: bool
```
Flags: secret args only when untainted

#### C_WorldLootObject.IsWorldLootObjectByGUID
```lua
C_WorldLootObject.IsWorldLootObjectByGUID(guid: WOWGUID) -> isWorldLootObject: bool
```
Flags: secret args only when untainted

#### C_WorldLootObject.IsWorldLootObjectInRange
```lua
C_WorldLootObject.IsWorldLootObjectInRange(unitToken: UnitToken) -> isWorldLootObjectInRange: bool
```
Flags: secret args only when untainted

#### C_WorldLootObject.OnWorldLootObjectClick
```lua
C_WorldLootObject.OnWorldLootObjectClick(unitToken: UnitToken, isLeftClick: bool)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `WORLD_LOOT_OBJECT_INFO_UPDATED` | guid | ✅ | ✅ |  |

## Tables (enums and structures)

### WorldLootObjectInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `inventoryType` | InventoryType |  |
| `atMaxQuality` | bool |  |
| `isUpgrade` | bool |  |

