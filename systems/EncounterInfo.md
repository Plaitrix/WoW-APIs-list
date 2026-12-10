# EncounterInfo (`C_EncounterInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `BOSS_KILL` | encounterID, encounterName | ✅ | ✅ |  |
| `DISABLE_LOW_LEVEL_RAID` |  | ✅ | ✅ |  |
| `ENABLE_LOW_LEVEL_RAID` |  | ✅ | ✅ |  |
| `ENCOUNTER_END` | encounterID, encounterName, difficultyID, groupSize, success, encounterUnitStatus | ✅ | ✅ |  |
| `ENCOUNTER_START` | encounterID, encounterName, difficultyID, groupSize | ✅ | ✅ |  |
| `INSTANCE_LOCK_START` |  | ✅ | ✅ |  |
| `INSTANCE_LOCK_STOP` |  | ✅ | ✅ |  |
| `INSTANCE_LOCK_WARNING` |  | ✅ | ✅ |  |
| `RAID_TARGET_UPDATE` |  | ✅ | ✅ |  |
| `UPDATE_INSTANCE_INFO` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### EncounterUnitStatus (Structure)
| Field | Type | Notes |
|---|---|---|
| `creatureID` | number |  |
| `creatureName` | string |  |
| `remainingHealthPercent` | number |  |

