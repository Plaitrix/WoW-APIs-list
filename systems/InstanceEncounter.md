# InstanceEncounter (`C_InstanceEncounter`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_InstanceEncounter.IsEncounterInProgress()` | isInProgress |  |
| `C_InstanceEncounter.IsEncounterLimitingResurrections()` | isLimitingResurrections |  |
| `C_InstanceEncounter.IsEncounterSuppressingRelease()` | isSuppressingRelease |  |
| `C_InstanceEncounter.ShouldShowTimelineForEncounter()` | shouldShow |  |

### Signatures

#### C_InstanceEncounter.IsEncounterInProgress
```lua
C_InstanceEncounter.IsEncounterInProgress() -> isInProgress: bool
```

#### C_InstanceEncounter.IsEncounterLimitingResurrections
```lua
C_InstanceEncounter.IsEncounterLimitingResurrections() -> isLimitingResurrections: bool
```

#### C_InstanceEncounter.IsEncounterSuppressingRelease
```lua
C_InstanceEncounter.IsEncounterSuppressingRelease() -> isSuppressingRelease: bool
```

#### C_InstanceEncounter.ShouldShowTimelineForEncounter
```lua
C_InstanceEncounter.ShouldShowTimelineForEncounter() -> shouldShow: bool
```

## Events

| Event | Payload | Notes |
|---|---|---|
| `ENCOUNTER_STATE_CHANGED` | isInProgress | callback |
| `INSTANCE_ENCOUNTER_ADD_TIMER` | timeRemaining |  |
| `INSTANCE_ENCOUNTER_ENGAGE_UNIT` |  |  |
| `INSTANCE_ENCOUNTER_OBJECTIVE_COMPLETE` | objectiveID |  |
| `INSTANCE_ENCOUNTER_OBJECTIVE_START` | objectiveID, objectiveProgress |  |
| `INSTANCE_ENCOUNTER_OBJECTIVE_UPDATE` | objectiveID, objectiveProgress |  |

