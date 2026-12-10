# LossOfControl (`C_LossOfControl`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_LossOfControl.GetActiveLossOfControlData(index)` | event | ✅ | ✅ |  |
| `C_LossOfControl.GetActiveLossOfControlDataByUnit(unitToken, index)` | event | ✅ | ✅ |  |
| `C_LossOfControl.GetActiveLossOfControlDataCount()` | count | ✅ | ✅ |  |
| `C_LossOfControl.GetActiveLossOfControlDataCountByUnit(unitToken)` | count | ✅ | ✅ |  |
| `C_LossOfControl.GetActiveLossOfControlDuration(unitToken, index)` | duration | ✅ | ✅ |  |

### Signatures

#### C_LossOfControl.GetActiveLossOfControlData
```lua
C_LossOfControl.GetActiveLossOfControlData(index: luaIndex) -> event: LossOfControlData?
```
Flags: secret args only when untainted

#### C_LossOfControl.GetActiveLossOfControlDataByUnit
```lua
C_LossOfControl.GetActiveLossOfControlDataByUnit(unitToken: UnitToken, index: luaIndex) -> event: LossOfControlData?
```
Flags: secret args only when untainted

#### C_LossOfControl.GetActiveLossOfControlDataCount
```lua
C_LossOfControl.GetActiveLossOfControlDataCount() -> count: number
```

#### C_LossOfControl.GetActiveLossOfControlDataCountByUnit
```lua
C_LossOfControl.GetActiveLossOfControlDataCountByUnit(unitToken: UnitToken) -> count: number
```
Flags: secret args only when untainted

#### C_LossOfControl.GetActiveLossOfControlDuration
```lua
C_LossOfControl.GetActiveLossOfControlDuration(unitToken: UnitToken, index: luaIndex) -> duration: LuaDurationObject?
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `LOSS_OF_CONTROL_ADDED` | unitTarget, effectIndex | ✅ | ✅ |  |
| `LOSS_OF_CONTROL_COMMENTATOR_ADDED` | victim, effectIndex | ✅ | ✅ |  |
| `LOSS_OF_CONTROL_COMMENTATOR_UPDATE` | victim | ✅ | ✅ | unique |
| `LOSS_OF_CONTROL_UPDATE` | unitTarget | ✅ | ✅ | unique |
| `PLAYER_CONTROL_GAINED` |  | ✅ | ✅ |  |
| `PLAYER_CONTROL_LOST` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### LossOfControlData (Structure)
| Field | Type | Notes |
|---|---|---|
| `locType` | cstring |  |
| `spellID` | number |  |
| `displayText` | cstring |  |
| `iconTexture` | number |  |
| `startTime` | number? |  |
| `timeRemaining` | number? |  |
| `duration` | number? |  |
| `lockoutSchool` | number |  |
| `priority` | number |  |
| `displayType` | number |  |
| `auraInstanceID` | number? |  |

