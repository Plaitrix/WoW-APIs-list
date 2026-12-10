# AdventureJournal (`C_AdventureJournal`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `AJ_DUNGEON_ACTION` | lfgDungeonID | ✅ | ✅ |  |
| `AJ_OPEN` |  | ✅ | ✅ |  |
| `AJ_OPEN_COLLECTIONS_ACTION` |  | ✅ | ✅ |  |
| `AJ_PVE_LFG_ACTION` |  | ✅ | ✅ |  |
| `AJ_PVP_ACTION` | battleMasterListID | ✅ | ✅ |  |
| `AJ_PVP_LFG_ACTION` |  | ✅ | ✅ |  |
| `AJ_PVP_RBG_ACTION` |  | ✅ | ✅ |  |
| `AJ_PVP_SKIRMISH_ACTION` |  | ✅ | ✅ |  |
| `AJ_PVP_SPECIAL_BG_ACTION` |  | ✅ | ✅ |  |
| `AJ_PVP_TRAINING_GROUNDS_ACTION` |  | ✅ | ✅ |  |
| `AJ_QUEST_LOG_OPEN` | questID, uiMapID | ✅ | ✅ |  |
| `AJ_RAID_ACTION` | lfgDungeonID | ✅ | ✅ |  |
| `AJ_REFRESH_DISPLAY` | newAdventureNotice | ✅ | ✅ |  |
| `AJ_REWARD_DATA_RECEIVED` |  | ✅ | ✅ | unique |

