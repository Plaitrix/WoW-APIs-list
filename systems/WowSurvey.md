# WowSurvey (`C_WowSurvey`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_WowSurvey.OpenSurvey()` |  | restricted |
| `C_WowSurvey.TriggerSurveyServe(deliveryMoment)` |  |  |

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

| Event | Payload | Notes |
|---|---|---|
| `SURVEY_DELIVERED` |  |  |

