# InvasionInfo (`C_InvasionInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_InvasionInfo.AreInvasionsAvailable()` | areInvasionsAvailable | ✅ | ✅ |  |
| `C_InvasionInfo.GetInvasionForUiMapID(uiMapID)` | invasionID | ✅ | ✅ |  |
| `C_InvasionInfo.GetInvasionInfo(invasionID)` | invasionInfo | ✅ | ✅ |  |
| `C_InvasionInfo.GetInvasionTimeLeft(invasionID)` | timeLeftMinutes | ✅ | ✅ |  |

### Signatures

#### C_InvasionInfo.AreInvasionsAvailable
> Returns true if invasions are active in the same physical area as the player.
```lua
C_InvasionInfo.AreInvasionsAvailable() -> areInvasionsAvailable: bool
```

#### C_InvasionInfo.GetInvasionForUiMapID
```lua
C_InvasionInfo.GetInvasionForUiMapID(uiMapID: number) -> invasionID: number?
```
Flags: secret args only when untainted

#### C_InvasionInfo.GetInvasionInfo
```lua
C_InvasionInfo.GetInvasionInfo(invasionID: number) -> invasionInfo: InvasionMapInfo
```
Flags: secret args only when untainted

#### C_InvasionInfo.GetInvasionTimeLeft
```lua
C_InvasionInfo.GetInvasionTimeLeft(invasionID: number) -> timeLeftMinutes: number?
```
Flags: secret args only when untainted

## Tables (enums and structures)

### InvasionMapInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `invasionID` | number |  |
| `name` | string |  |
| `position` | Vector2DMixin |  |
| `atlasName` | textureAtlas |  |
| `rewardQuestID` | number? |  |

