# Trainer (`C_Trainer`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Trainer.GetCategorizeTrainerUI()` | value | ✅ | ✅ |  |
| `C_Trainer.GetTrainerType()` | trainerType | ✅ | ✅ |  |
| `C_Trainer.SetCategorizeTrainerUI(value)` |  | ✅ | ✅ |  |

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

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `TRAINER_CLOSED` |  | ✅ | ✅ |  |
| `TRAINER_DESCRIPTION_UPDATE` |  | ✅ | ✅ |  |
| `TRAINER_SERVICE_INFO_NAME_UPDATE` |  | ✅ | ✅ | unique |
| `TRAINER_SHOW` |  | ✅ | ✅ |  |
| `TRAINER_UPDATE` |  | ✅ | ✅ |  |

