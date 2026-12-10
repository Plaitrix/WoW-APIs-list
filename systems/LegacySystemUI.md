# LegacySystemUI (`C_LegacySystem`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_LegacySystem.GetCurrentLegacyPoints()` | level |  |
| `C_LegacySystem.GetLegacyRewardTrackData()` | data |  |
| `C_LegacySystem.GetLegacyRewardTrackLevels()` | levels |  |
| `C_LegacySystem.GetLegacyRewardTrackRewardsForLevel(level)` | rewards |  |

### Signatures

#### C_LegacySystem.GetCurrentLegacyPoints
```lua
C_LegacySystem.GetCurrentLegacyPoints() -> level: number
```

#### C_LegacySystem.GetLegacyRewardTrackData
```lua
C_LegacySystem.GetLegacyRewardTrackData() -> data: LegacyRewardTrackData
```

#### C_LegacySystem.GetLegacyRewardTrackLevels
```lua
C_LegacySystem.GetLegacyRewardTrackLevels() -> levels: LegacyRewardTrackLevelInfo[]
```

#### C_LegacySystem.GetLegacyRewardTrackRewardsForLevel
```lua
C_LegacySystem.GetLegacyRewardTrackRewardsForLevel(level: number) -> rewards: LegacyRewardTrackRewardInfo[]
```
Flags: secret args only when untainted

## Tables (enums and structures)

### LegacyRewardTrackData (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `renownLevel` | number |  |
| `maxLevel` | number |  |
| `textureKit` | textureKit |  |
| `factionFontColor` | DBColorExport? |  |

### LegacyRewardTrackLevelInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `level` | number |  |
| `locked` | bool |  |
| `isMilestone` | bool |  |
| `isCapstone` | bool |  |

### LegacyRewardTrackRewardInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `itemID` | number? |  |
| `icon` | fileID? |  |
| `name` | cstring? |  |
| `description` | cstring? |  |
| `rewardType` | number? |  |

