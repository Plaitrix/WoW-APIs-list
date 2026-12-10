# RaidMarkers (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `CanBeRaidTarget(target)` | result | ✅ | ✅ |  |
| `ClearRaidMarker(raidMarkerIndex)` |  | ✅ | ✅ | restricted |
| `GetNextAvailableRaidTargetMarkerIndex(startIndex, reverseSearch, wrapSearch, treatDeadNonFriendlyAsAvailable)` | nextAvailableRaidTargetMarkerIndex | ✅ | ✅ | secret in chat lockdown |
| `GetRaidTargetIndex(target)` | result | ✅ | ✅ | secret returns |
| `IsRaidMarkerActive(index)` | result | ✅ | ✅ | secret in chat lockdown |
| `IsRaidMarkerSystemEnabled()` | enabled | ✅ | ✅ |  |
| `PlaceRaidMarker(index, [token])` |  | ✅ | ✅ | restricted |
| `RemoveRaidTargets()` |  | ✅ | ✅ | restricted |
| `SetRaidTarget(target, userIndex)` |  | ✅ | ✅ | restricted |

### Signatures

#### CanBeRaidTarget
```lua
CanBeRaidTarget(target: UnitToken) -> result: bool
```
Flags: secret args only when untainted

#### ClearRaidMarker
```lua
ClearRaidMarker(raidMarkerIndex: luaIndex)
```
Flags: restricted, secret args only when untainted

#### GetNextAvailableRaidTargetMarkerIndex
```lua
GetNextAvailableRaidTargetMarkerIndex(startIndex: luaIndex, reverseSearch: bool, wrapSearch: bool, treatDeadNonFriendlyAsAvailable: bool) -> nextAvailableRaidTargetMarkerIndex: luaIndex
```
Flags: secret in chat lockdown, secret args only when untainted

#### GetRaidTargetIndex
```lua
GetRaidTargetIndex(target: UnitToken) -> result: luaIndex?
```
Flags: secret returns, secret args only when untainted

#### IsRaidMarkerActive
```lua
IsRaidMarkerActive(index: luaIndex) -> result: bool
```
Flags: secret in chat lockdown, secret args only when untainted

#### IsRaidMarkerSystemEnabled
```lua
IsRaidMarkerSystemEnabled() -> enabled: bool
```

#### PlaceRaidMarker
```lua
PlaceRaidMarker(index: luaIndex, token: cstring?)
```
Flags: restricted, secret args only when untainted

#### RemoveRaidTargets
> Removes all assigned raid target markers.
```lua
RemoveRaidTargets()
```
Flags: restricted

#### SetRaidTarget
```lua
SetRaidTarget(target: UnitToken, userIndex: luaIndex)
```
Flags: restricted, secret args only when untainted

