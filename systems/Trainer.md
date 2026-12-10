# Trainer (`C_Trainer`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_Trainer.GetCategorizeTrainerUI()` | value |  |
| `C_Trainer.GetTrainerType()` | trainerType |  |
| `C_Trainer.SetCategorizeTrainerUI(value)` |  |  |

### Signatures

#### C_Trainer.GetCategorizeTrainerUI
```lua
C_Trainer.GetCategorizeTrainerUI() -> value: bool
```

#### C_Trainer.GetTrainerType
```lua
C_Trainer.GetTrainerType() -> trainerType: TrainerType
```

#### C_Trainer.SetCategorizeTrainerUI
```lua
C_Trainer.SetCategorizeTrainerUI(value: bool)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `TRAINER_CLOSED` |  |  |
| `TRAINER_DESCRIPTION_UPDATE` |  |  |
| `TRAINER_SERVICE_INFO_NAME_UPDATE` |  | unique |
| `TRAINER_SHOW` |  |  |
| `TRAINER_UPDATE` |  |  |

