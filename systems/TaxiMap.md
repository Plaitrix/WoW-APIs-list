# TaxiMap (`C_TaxiMap`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_TaxiMap.GetAllTaxiNodes(uiMapID)` | taxiNodes | ✅ | ✅ |  |
| `C_TaxiMap.GetTaxiNodesForMap(uiMapID)` | mapTaxiNodes | ✅ | ✅ |  |
| `C_TaxiMap.ShouldMapShowTaxiNodes(uiMapID)` | shouldShowNodes | ✅ | ✅ |  |

### Signatures

#### C_TaxiMap.GetAllTaxiNodes
> Returns information on taxi nodes at the current flight master.
```lua
C_TaxiMap.GetAllTaxiNodes(uiMapID: number) -> taxiNodes: TaxiNodeInfo[]
```
Flags: secret args only when untainted

#### C_TaxiMap.GetTaxiNodesForMap
> Returns information on taxi nodes for a given map, without considering the current flight master.
```lua
C_TaxiMap.GetTaxiNodesForMap(uiMapID: number) -> mapTaxiNodes: MapTaxiNodeInfo[]
```
Flags: secret args only when untainted

#### C_TaxiMap.ShouldMapShowTaxiNodes
```lua
C_TaxiMap.ShouldMapShowTaxiNodes(uiMapID: number) -> shouldShowNodes: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `TAXIMAP_CLOSED` |  | ✅ | ✅ |  |
| `TAXIMAP_OPENED` | system | ✅ | ✅ |  |
| `TAXI_NODE_STATUS_CHANGED` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### FlightPathFaction (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Neutral` | FlightPathFaction | = 0 |
| `Horde` | FlightPathFaction | = 1 |
| `Alliance` | FlightPathFaction | = 2 |

### FlightPathState (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Current` | FlightPathState | = 0 |
| `Reachable` | FlightPathState | = 1 |
| `Unreachable` | FlightPathState | = 2 |

### MapTaxiNodeInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `nodeID` | number |  |
| `position` | Vector2DMixin |  |
| `name` | cstring |  |
| `atlasName` | cstring |  |
| `faction` | FlightPathFaction |  |
| `textureKit` | textureKit |  |
| `isUndiscovered` | bool |  |

### TaxiNodeInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `nodeID` | number |  |
| `position` | Vector2DMixin |  |
| `name` | cstring |  |
| `state` | FlightPathState |  |
| `slotIndex` | luaIndex |  |
| `textureKit` | textureKit |  |
| `useSpecialIcon` | bool |  |
| `specialIconCostString` | string? |  |
| `isMapLayerTransition` | bool |  |

