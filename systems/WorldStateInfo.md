# WorldStateInfo (`C_WorldStateInfo`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Events

| Event | Payload | Notes |
|---|---|---|
| `CANCEL_PLAYER_COUNTDOWN` | initiatedBy, informChat, initiatedByName | secret in chat lockdown |
| `START_PLAYER_COUNTDOWN` | initiatedBy, timeRemaining, totalTime, informChat, initiatedByName | secret in chat lockdown |
| `START_TIMER` | timerType, timeRemaining, totalTime |  |
| `STOP_TIMER_OF_TYPE` | timerType |  |
| `WORLD_STATE_TIMER_START` | timerID |  |
| `WORLD_STATE_TIMER_STOP` | timerID |  |

