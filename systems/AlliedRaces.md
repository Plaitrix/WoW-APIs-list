# AlliedRaces (`C_AlliedRaces`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_AlliedRaces.GetAllRacialAbilitiesFromID(raceID)` | allDisplayInfo |  |
| `C_AlliedRaces.GetRaceInfoByID(raceID)` | info |  |

### Signatures

#### C_AlliedRaces.GetAllRacialAbilitiesFromID
```lua
C_AlliedRaces.GetAllRacialAbilitiesFromID(raceID: number) -> allDisplayInfo: AlliedRaceRacialAbility[]
```
Flags: secret args only when untainted

#### C_AlliedRaces.GetRaceInfoByID
```lua
C_AlliedRaces.GetRaceInfoByID(raceID: number) -> info: AlliedRaceInfo
```
Flags: secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `ALLIED_RACE_CLOSE` |  |  |
| `ALLIED_RACE_OPEN` | raceID |  |

## Tables (enums and structures)

### AlliedRaceInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `raceID` | number |  |
| `maleModelID` | number |  |
| `femaleModelID` | number |  |
| `achievementIds` | number[] |  |
| `maleName` | cstring |  |
| `femaleName` | cstring |  |
| `description` | cstring |  |
| `raceFileString` | cstring |  |
| `crestAtlas` | textureAtlas |  |
| `modelBackgroundAtlas` | textureAtlas |  |
| `bannerColor` | ColorMixin |  |

### AlliedRaceRacialAbility (Structure)
| Field | Type | Notes |
|---|---|---|
| `description` | cstring |  |
| `name` | cstring |  |
| `icon` | fileID |  |

