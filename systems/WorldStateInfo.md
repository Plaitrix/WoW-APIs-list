# WorldStateInfo (`C_WorldStateInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `CANCEL_PLAYER_COUNTDOWN` | initiatedBy, informChat, initiatedByName | ✅ | ✅ | secret in chat lockdown |
| `START_PLAYER_COUNTDOWN` | initiatedBy, timeRemaining, totalTime, informChat, initiatedByName | ✅ | ✅ | secret in chat lockdown |
| `START_TIMER` | timerType, timeRemaining, totalTime | ✅ | ✅ |  |
| `STOP_TIMER_OF_TYPE` | timerType | ✅ | ✅ |  |
| `WORLD_STATE_TIMER_START` | timerID | ✅ | ✅ |  |
| `WORLD_STATE_TIMER_STOP` | timerID | ✅ | ✅ |  |

