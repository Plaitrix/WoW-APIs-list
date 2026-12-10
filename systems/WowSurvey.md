# WowSurvey (`C_WowSurvey`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_WowSurvey.OpenSurvey()` |  | ✅ | ✅ | restricted |
| `C_WowSurvey.TriggerSurveyServe(deliveryMoment)` |  | ✅ | ✅ |  |

### Signatures

#### C_WowSurvey.OpenSurvey
```lua
C_WowSurvey.OpenSurvey()
```
Flags: restricted

#### C_WowSurvey.TriggerSurveyServe
```lua
C_WowSurvey.TriggerSurveyServe(deliveryMoment: SurveyDeliveryMoment)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `SURVEY_DELIVERED` |  | ✅ | ✅ |  |

