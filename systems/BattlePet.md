# BattlePet (`C_BattlePet`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `PET_BATTLE_ABILITY_CHANGED` | owner, petIndex, abilityID | ✅ | ✅ |  |
| `PET_BATTLE_ACTION_SELECTED` |  | ✅ | ✅ |  |
| `PET_BATTLE_AURA_APPLIED` | owner, petIndex, auraInstanceID | ✅ | ✅ |  |
| `PET_BATTLE_AURA_CANCELED` | owner, petIndex, auraInstanceID | ✅ | ✅ |  |
| `PET_BATTLE_AURA_CHANGED` | owner, petIndex, auraInstanceID | ✅ | ✅ |  |
| `PET_BATTLE_CAPTURED` | owner, petIndex | ✅ | ✅ |  |
| `PET_BATTLE_CLOSE` |  | ✅ | ✅ |  |
| `PET_BATTLE_FINAL_ROUND` | owner | ✅ | ✅ |  |
| `PET_BATTLE_HEALTH_CHANGED` | owner, petIndex, healthChange | ✅ | ✅ |  |
| `PET_BATTLE_LEVEL_CHANGED` | owner, petIndex, newLevel | ✅ | ✅ |  |
| `PET_BATTLE_MAX_HEALTH_CHANGED` | owner, petIndex, healthChange | ✅ | ✅ |  |
| `PET_BATTLE_OPENING_DONE` |  | ✅ | ✅ |  |
| `PET_BATTLE_OPENING_START` |  | ✅ | ✅ |  |
| `PET_BATTLE_OVER` |  | ✅ | ✅ |  |
| `PET_BATTLE_OVERRIDE_ABILITY` | abilityIndex | ✅ | ✅ |  |
| `PET_BATTLE_PET_CHANGED` | owner | ✅ | ✅ |  |
| `PET_BATTLE_PET_ROUND_PLAYBACK_COMPLETE` | roundNumber | ✅ | ✅ |  |
| `PET_BATTLE_PET_ROUND_RESULTS` | roundNumber | ✅ | ✅ |  |
| `PET_BATTLE_PET_TYPE_CHANGED` | owner, petIndex, stateValue | ✅ | ✅ |  |
| `PET_BATTLE_PVP_DUEL_REQUESTED` | fullName | ✅ | ✅ |  |
| `PET_BATTLE_PVP_DUEL_REQUEST_CANCEL` |  | ✅ | ✅ |  |
| `PET_BATTLE_QUEUE_PROPOSAL_ACCEPTED` |  | ✅ | ✅ |  |
| `PET_BATTLE_QUEUE_PROPOSAL_DECLINED` |  | ✅ | ✅ |  |
| `PET_BATTLE_QUEUE_PROPOSE_MATCH` |  | ✅ | ✅ |  |
| `PET_BATTLE_QUEUE_STATUS` |  | ✅ | ✅ |  |
| `PET_BATTLE_XP_CHANGED` | owner, petIndex, xpChange | ✅ | ✅ |  |

