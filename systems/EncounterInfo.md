# EncounterInfo (`C_EncounterInfo`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Events

| Event | Payload | Notes |
|---|---|---|
| `BOSS_KILL` | encounterID, encounterName |  |
| `DISABLE_LOW_LEVEL_RAID` |  |  |
| `ENABLE_LOW_LEVEL_RAID` |  |  |
| `ENCOUNTER_END` | encounterID, encounterName, difficultyID, groupSize, success, encounterUnitStatus |  |
| `ENCOUNTER_START` | encounterID, encounterName, difficultyID, groupSize |  |
| `INSTANCE_LOCK_START` |  |  |
| `INSTANCE_LOCK_STOP` |  |  |
| `INSTANCE_LOCK_WARNING` |  |  |
| `RAID_TARGET_UPDATE` |  |  |
| `UPDATE_INSTANCE_INFO` |  |  |

## Tables (enums and structures)

### EncounterUnitStatus (Structure)
| Field | Type | Notes |
|---|---|---|
| `creatureID` | number |  |
| `creatureName` | string |  |
| `remainingHealthPercent` | number |  |

