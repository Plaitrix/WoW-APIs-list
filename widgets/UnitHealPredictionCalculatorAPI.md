# UnitHealPredictionCalculatorAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `EvaluateCurrentHealthPercent(curve)` | result | ✅ | ✅ |  |
| `EvaluateMissingHealthPercent(curve)` | result | ✅ | ✅ |  |
| `GetCurrentHealth()` | currentHealth | ✅ | ✅ |  |
| `GetCurrentHealthPercent()` | currentHealthPercent | ✅ | ✅ |  |
| `GetDamageAbsorbClampMode()` | damageAbsorbClampMode | ✅ | ✅ | never secret |
| `GetDamageAbsorbs()` | amount, clamped | ✅ | ✅ |  |
| `GetHealAbsorbClampMode()` | healAbsorbClampMode | ✅ | ✅ | never secret |
| `GetHealAbsorbMode()` | healAbsorbMode | ✅ | ✅ | never secret |
| `GetHealAbsorbs()` | amount, clamped | ✅ | ✅ |  |
| `GetIncomingHealClampMode()` | incomingHealClampMode | ✅ | ✅ | never secret |
| `GetIncomingHealOverflowPercent()` | incomingHealOverflowPercent | ✅ | ✅ | never secret |
| `GetIncomingHeals()` | amount, amountFromHealer, amountFromOthers, clamped | ✅ | ✅ |  |
| `GetMaximumDamageAbsorbs()` | maximumDamageAbsorbs | ✅ | ✅ |  |
| `GetMaximumHealAbsorbs()` | maximumHealAbsorbs | ✅ | ✅ |  |
| `GetMaximumHealth()` | maximumHealth | ✅ | ✅ |  |
| `GetMaximumHealthMode()` | maximumHealthMode | ✅ | ✅ | never secret |
| `GetMaximumIncomingHeals()` | maximumIncomingHeals | ✅ | ✅ |  |
| `GetMissingHealth()` | missingHealth | ✅ | ✅ |  |
| `GetMissingHealthPercent()` | missingHealthPercent | ✅ | ✅ |  |
| `GetPredictedValues()` | predictedValues | ✅ | ✅ |  |
| `GetTotalDamageAbsorbs()` | totalDamageAbsorbs | ✅ | ✅ |  |
| `GetTotalHealAbsorbs()` | totalHealAbsorbs | ✅ | ✅ |  |
| `GetTotalIncomingHeals()` | totalIncomingHeals | ✅ | ✅ |  |
| `GetTotalIncomingHealsFromHealer()` | totalIncomingHealsFromHealer | ✅ | ✅ |  |
| `HasSecretValues()` | hasSecretValues | ✅ | ✅ | never secret |
| `Reset()` |  | ✅ | ✅ |  |
| `ResetPredictedValues()` |  | ✅ | ✅ |  |
| `SetDamageAbsorbClampMode(damageAbsorbClampMode)` |  | ✅ | ✅ | no secret args |
| `SetHealAbsorbClampMode(healAbsorbClampMode)` |  | ✅ | ✅ | no secret args |
| `SetHealAbsorbMode(healAbsorbMode)` |  | ✅ | ✅ | no secret args |
| `SetIncomingHealClampMode(incomingHealClampMode)` |  | ✅ | ✅ | no secret args |
| `SetIncomingHealOverflowPercent(incomingHealOverflowPercent)` |  | ✅ | ✅ | no secret args |
| `SetMaximumHealthMode(maximumHealthMode)` |  | ✅ | ✅ | no secret args |
| `SetPredictedValues(predictedValues)` |  | ✅ | ✅ |  |
| `SetToDefaults()` |  | ✅ | ✅ |  |

### Signatures

#### EvaluateCurrentHealthPercent
> Calculates the percentage of current unit health and evaluates it against the supplied curve.
```lua
EvaluateCurrentHealthPercent(curve: LuaCurveObjectBase) -> result: LuaCurveEvaluatedResult
```
Flags: secret args only when untainted

#### EvaluateMissingHealthPercent
> Calculates the percentage of missing unit health and evaluates it against the supplied curve.
```lua
EvaluateMissingHealthPercent(curve: LuaCurveObjectBase) -> result: LuaCurveEvaluatedResult
```
Flags: secret args only when untainted

#### GetCurrentHealth
> Returns the base amount of unit health.
```lua
GetCurrentHealth() -> currentHealth: number
```

#### GetCurrentHealthPercent
> Returns the percentage of current unit health.
```lua
GetCurrentHealthPercent() -> currentHealthPercent: number
```

#### GetDamageAbsorbClampMode
> Returns the configured damage absorb clamping mode.
```lua
GetDamageAbsorbClampMode() -> damageAbsorbClampMode: UnitDamageAbsorbClampMode
```
Flags: never secret

#### GetDamageAbsorbs
> Calculates damage absorb values and clamping according to the configured options.
```lua
GetDamageAbsorbs() -> amount: number, clamped: bool
```

#### GetHealAbsorbClampMode
> Returns the configured heal absorb clamping mode.
```lua
GetHealAbsorbClampMode() -> healAbsorbClampMode: UnitHealAbsorbClampMode
```
Flags: never secret

#### GetHealAbsorbMode
> Returns the configured heal absorb processing mode.
```lua
GetHealAbsorbMode() -> healAbsorbMode: UnitHealAbsorbMode
```
Flags: never secret

#### GetHealAbsorbs
> Calculates heal absorb values and clamping according to the configured options.
```lua
GetHealAbsorbs() -> amount: number, clamped: bool
```

#### GetIncomingHealClampMode
> Returns the configured incoming heal clamping mode.
```lua
GetIncomingHealClampMode() -> incomingHealClampMode: UnitIncomingHealClampMode
```
Flags: never secret

#### GetIncomingHealOverflowPercent
> Returns the configured incoming heal maximum overflow percentage.
```lua
GetIncomingHealOverflowPercent() -> incomingHealOverflowPercent: number
```
Flags: never secret

#### GetIncomingHeals
> Calculates incoming heal values and clamping according to the configured options.
```lua
GetIncomingHeals() -> amount: number, amountFromHealer: number, amountFromOthers: number, clamped: bool
```

#### GetMaximumDamageAbsorbs
> Returns the maximum clamping amount for damage absorbs.
```lua
GetMaximumDamageAbsorbs() -> maximumDamageAbsorbs: number
```

#### GetMaximumHealAbsorbs
> Returns the maximum clamping amount for heal absorbs.
```lua
GetMaximumHealAbsorbs() -> maximumHealAbsorbs: number
```

#### GetMaximumHealth
> Returns the base amount of maximum unit health.
```lua
GetMaximumHealth() -> maximumHealth: number
```

#### GetMaximumHealthMode
> Returns the configured maximum health mode.
```lua
GetMaximumHealthMode() -> maximumHealthMode: UnitMaximumHealthMode
```
Flags: never secret

#### GetMaximumIncomingHeals
> Returns the maximum clamping amount for incoming heals.
```lua
GetMaximumIncomingHeals() -> maximumIncomingHeals: number
```

#### GetMissingHealth
> Returns the base amount of missing unit health.
```lua
GetMissingHealth() -> missingHealth: number
```

#### GetMissingHealthPercent
> Returns the percentage of missing unit health.
```lua
GetMissingHealthPercent() -> missingHealthPercent: number
```

#### GetPredictedValues
> Returns the raw total figures used for data calculations.
```lua
GetPredictedValues() -> predictedValues: UnitHealPredictionValues
```

#### GetTotalDamageAbsorbs
> Returns the base total amount of all applied damage absorb shields.
```lua
GetTotalDamageAbsorbs() -> totalDamageAbsorbs: number
```

#### GetTotalHealAbsorbs
> Returns the base total amount of all applied heal absorption effects.
```lua
GetTotalHealAbsorbs() -> totalHealAbsorbs: number
```

#### GetTotalIncomingHeals
> Returns the base total amount of all incoming heals.
```lua
GetTotalIncomingHeals() -> totalIncomingHeals: number
```

#### GetTotalIncomingHealsFromHealer
> Returns the base total amount of all incoming heals from the healer unit, if any.
```lua
GetTotalIncomingHealsFromHealer() -> totalIncomingHealsFromHealer: number
```

#### HasSecretValues
> Returns true if the object has been configured with any secret values.
```lua
HasSecretValues() -> hasSecretValues: bool
```
Flags: never secret

#### Reset
> Resets all stored state on the object.
```lua
Reset()
```

#### ResetPredictedValues
> Resets all stored healing values used for calculations.
```lua
ResetPredictedValues()
```

#### SetDamageAbsorbClampMode
> Changes the clamping mode used when calculating damage absorb amounts.
```lua
SetDamageAbsorbClampMode(damageAbsorbClampMode: UnitDamageAbsorbClampMode)
```
Flags: no secret args

#### SetHealAbsorbClampMode
> Changes the clamping mode used when calculating heal absorb amounts.
```lua
SetHealAbsorbClampMode(healAbsorbClampMode: UnitHealAbsorbClampMode)
```
Flags: no secret args

#### SetHealAbsorbMode
> Changes the processing mode used when calculating both heal absorb and incoming heal amounts.
```lua
SetHealAbsorbMode(healAbsorbMode: UnitHealAbsorbMode)
```
Flags: no secret args

#### SetIncomingHealClampMode
> Changes the clamping mode used when calculating incoming heal amounts.
```lua
SetIncomingHealClampMode(incomingHealClampMode: UnitIncomingHealClampMode)
```
Flags: no secret args

#### SetIncomingHealOverflowPercent
> Changes the maximum overflow percentage for incoming heals. Increasing this to a value over 1.0 will mean that incoming heals can extend beyond maximum health.
```lua
SetIncomingHealOverflowPercent(incomingHealOverflowPercent: number)
```
Flags: no secret args

#### SetMaximumHealthMode
> Changes the calculation mode for maximum health values used for clamping.
```lua
SetMaximumHealthMode(maximumHealthMode: UnitMaximumHealthMode)
```
Flags: no secret args

#### SetPredictedValues
> Sets the healing values used for all calculations.
```lua
SetPredictedValues(predictedValues: UnitHealPredictionValues)
```
Flags: secret args only when untainted

#### SetToDefaults
> Resets all state on the object, and clears the secret values flag.
```lua
SetToDefaults()
```

