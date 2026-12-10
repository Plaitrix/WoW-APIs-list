# SwingTimer (`C_SwingTimer`)

- **Retail** (12.1.7, build 71401, interface 120107): ❌ not in Retail
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes (Forever only)

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_SwingTimer.EnableRangeCheck(swingType, enable)` |  | ❌ | ✅ |  |
| `C_SwingTimer.IsTargetWithinSwingRange(swingType)` | isInRange | ❌ | ✅ |  |

### Signatures

#### C_SwingTimer.EnableRangeCheck
> Used in conjunction with PlayerSwingRangeUpdate to inform the UI when the current target goes in or out of auto attack range.
```lua
C_SwingTimer.EnableRangeCheck(swingType: PlayerSwingType, enable: bool)
```
Forever only (not in Retail).
Flags: secret args only when untainted

#### C_SwingTimer.IsTargetWithinSwingRange
> Whether the current target is within range of the player's auto attack for the given swing type. Auto attacks only ever apply to the current target, so no other unit can be queried.
```lua
C_SwingTimer.IsTargetWithinSwingRange(swingType: PlayerSwingType) -> isInRange: bool?
```
Forever only (not in Retail).
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `PLAYER_SWING` | swingDuration, swingType | ❌ | ✅ |  |
| `PLAYER_SWING_RANGE_UPDATE` | swingType, isInRange, checksRange | ❌ | ✅ |  |

## Tables (enums and structures)

### PlayerSwingType (Enumeration)
Retail ❌ · Forever ✅
| Field | Type | Notes |
|---|---|---|
| `MainHand` | PlayerSwingType | = 0 |
| `OffHand` | PlayerSwingType | = 1 |
| `Ranged` | PlayerSwingType | = 2 |

