# SummonInfo (`C_SummonInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_SummonInfo.CancelSummon()` |  | ✅ | ✅ |  |
| `C_SummonInfo.ConfirmSummon()` |  | ✅ | ✅ |  |
| `C_SummonInfo.GetSummonConfirmAreaName()` | areaName | ✅ | ✅ |  |
| `C_SummonInfo.GetSummonConfirmSummoner()` | summoner | ✅ | ✅ |  |
| `C_SummonInfo.GetSummonConfirmTimeLeft()` | timeLeft | ✅ | ✅ |  |
| `C_SummonInfo.GetSummonReason()` | summonReason | ✅ | ✅ |  |
| `C_SummonInfo.IsSummonSkippingStartExperience()` | isSummonSkippingStartExperience | ✅ | ✅ |  |

### Signatures

#### C_SummonInfo.CancelSummon
```lua
C_SummonInfo.CancelSummon()
```

#### C_SummonInfo.ConfirmSummon
```lua
C_SummonInfo.ConfirmSummon()
```

#### C_SummonInfo.GetSummonConfirmAreaName
```lua
C_SummonInfo.GetSummonConfirmAreaName() -> areaName: string
```

#### C_SummonInfo.GetSummonConfirmSummoner
```lua
C_SummonInfo.GetSummonConfirmSummoner() -> summoner: string?
```

#### C_SummonInfo.GetSummonConfirmTimeLeft
```lua
C_SummonInfo.GetSummonConfirmTimeLeft() -> timeLeft: number
```

#### C_SummonInfo.GetSummonReason
```lua
C_SummonInfo.GetSummonReason() -> summonReason: number
```

#### C_SummonInfo.IsSummonSkippingStartExperience
```lua
C_SummonInfo.IsSummonSkippingStartExperience() -> isSummonSkippingStartExperience: bool
```

