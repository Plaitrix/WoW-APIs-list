# LegacySystemUI (`C_LegacySystem`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ❌ not in Forever

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_LegacySystem.GetCurrentLegacyPoints()` | level | ✅ | ❌ |  |
| `C_LegacySystem.GetLegacyRewardTrackData()` | data | ✅ | ❌ |  |
| `C_LegacySystem.GetLegacyRewardTrackLevels()` | levels | ✅ | ❌ |  |
| `C_LegacySystem.GetLegacyRewardTrackRewardsForLevel(level)` | rewards | ✅ | ❌ |  |

### Signatures

#### C_LegacySystem.GetCurrentLegacyPoints
```lua
C_LegacySystem.GetCurrentLegacyPoints() -> level: number
```
Not in Forever.

#### C_LegacySystem.GetLegacyRewardTrackData
```lua
C_LegacySystem.GetLegacyRewardTrackData() -> data: LegacyRewardTrackData
```
Not in Forever.

#### C_LegacySystem.GetLegacyRewardTrackLevels
```lua
C_LegacySystem.GetLegacyRewardTrackLevels() -> levels: LegacyRewardTrackLevelInfo[]
```
Not in Forever.

#### C_LegacySystem.GetLegacyRewardTrackRewardsForLevel
```lua
C_LegacySystem.GetLegacyRewardTrackRewardsForLevel(level: number) -> rewards: LegacyRewardTrackRewardInfo[]
```
Not in Forever.
Flags: secret args only when untainted

## Tables (enums and structures)

### LegacyRewardTrackData (Structure)
Retail ✅ · Forever ❌
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `renownLevel` | number |  |
| `maxLevel` | number |  |
| `textureKit` | textureKit |  |
| `factionFontColor` | DBColorExport? |  |

### LegacyRewardTrackLevelInfo (Structure)
Retail ✅ · Forever ❌
| Field | Type | Notes |
|---|---|---|
| `level` | number |  |
| `locked` | bool |  |
| `isMilestone` | bool |  |
| `isCapstone` | bool |  |

### LegacyRewardTrackRewardInfo (Structure)
Retail ✅ · Forever ❌
| Field | Type | Notes |
|---|---|---|
| `itemID` | number? |  |
| `icon` | fileID? |  |
| `name` | cstring? |  |
| `description` | cstring? |  |
| `rewardType` | number? |  |

