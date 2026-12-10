# SocialQueue (`C_SocialQueue`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_SocialQueue.GetAllGroups(allowNonJoinable, allowNonQueuedGroups)` | groupGUIDs | ✅ | ✅ |  |
| `C_SocialQueue.GetConfig()` | config | ✅ | ✅ |  |
| `C_SocialQueue.GetGroupForPlayer(playerGUID)` | groupGUID, isSoloQueueParty | ✅ | ✅ |  |
| `C_SocialQueue.GetGroupInfo(groupGUID)` | canJoin, numQueues, needTank, needHealer, needDamage, isSoloQueueParty, questSessionActive, leaderGUID | ✅ | ✅ |  |
| `C_SocialQueue.GetGroupMembers(groupGUID)` | groupMembers | ✅ | ✅ |  |
| `C_SocialQueue.GetGroupQueues(groupGUID)` | queues | ✅ | ✅ |  |
| `C_SocialQueue.RequestToJoin(groupGUID, applyAsTank, applyAsHealer, applyAsDamage)` | requestSuccessful | ✅ | ✅ |  |
| `C_SocialQueue.SignalToastDisplayed(groupGUID, priority)` |  | ✅ | ✅ |  |

### Signatures

#### C_SocialQueue.GetAllGroups
```lua
C_SocialQueue.GetAllGroups(allowNonJoinable: bool, allowNonQueuedGroups: bool) -> groupGUIDs: WOWGUID[]
```
Flags: secret args only when untainted

#### C_SocialQueue.GetConfig
```lua
C_SocialQueue.GetConfig() -> config: SocialQueueConfig
```

#### C_SocialQueue.GetGroupForPlayer
```lua
C_SocialQueue.GetGroupForPlayer(playerGUID: WOWGUID) -> groupGUID: WOWGUID, isSoloQueueParty: bool
```
Flags: secret args only when untainted

#### C_SocialQueue.GetGroupInfo
```lua
C_SocialQueue.GetGroupInfo(groupGUID: WOWGUID) -> canJoin: bool, numQueues: number, needTank: bool, needHealer: bool, needDamage: bool, isSoloQueueParty: bool, questSessionActive: bool, leaderGUID: WOWGUID
```
Flags: secret args only when untainted

#### C_SocialQueue.GetGroupMembers
```lua
C_SocialQueue.GetGroupMembers(groupGUID: WOWGUID) -> groupMembers: SocialQueuePlayerInfo[]
```
Flags: secret args only when untainted

#### C_SocialQueue.GetGroupQueues
```lua
C_SocialQueue.GetGroupQueues(groupGUID: WOWGUID) -> queues: SocialQueueGroupQueueInfo[]
```
Flags: secret args only when untainted

#### C_SocialQueue.RequestToJoin
```lua
C_SocialQueue.RequestToJoin(groupGUID: WOWGUID, applyAsTank: bool, applyAsHealer: bool, applyAsDamage: bool) -> requestSuccessful: bool
```
Flags: secret args only when untainted

#### C_SocialQueue.SignalToastDisplayed
```lua
C_SocialQueue.SignalToastDisplayed(groupGUID: WOWGUID, priority: number)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `SOCIAL_QUEUE_CONFIG_UPDATED` |  | ✅ | ✅ |  |
| `SOCIAL_QUEUE_UPDATE` | groupGUID, numAddedItems | ✅ | ✅ |  |

## Tables (enums and structures)

### SocialQueueConfig (Structure)
| Field | Type | Notes |
|---|---|---|
| `TOASTS_DISABLED` | bool |  |
| `TOAST_DURATION` | number |  |
| `DELAY_DURATION` | number |  |
| `QUEUE_MULTIPLIER` | number |  |
| `PLAYER_MULTIPLIER` | number |  |
| `PLAYER_FRIEND_VALUE` | number |  |
| `PLAYER_GUILD_VALUE` | number |  |
| `THROTTLE_INITIAL_THRESHOLD` | number |  |
| `THROTTLE_DECAY_TIME` | number |  |
| `THROTTLE_PRIORITY_SPIKE` | number |  |
| `THROTTLE_MIN_THRESHOLD` | number |  |
| `THROTTLE_PVP_PRIORITY_NORMAL` | number |  |
| `THROTTLE_PVP_PRIORITY_LOW` | number |  |
| `THROTTLE_PVP_HONOR_THRESHOLD` | number |  |
| `THROTTLE_LFGLIST_PRIORITY_DEFAULT` | number |  |
| `THROTTLE_LFGLIST_PRIORITY_ABOVE` | number |  |
| `THROTTLE_LFGLIST_PRIORITY_BELOW` | number |  |
| `THROTTLE_LFGLIST_ILVL_SCALING_ABOVE` | number |  |
| `THROTTLE_LFGLIST_ILVL_SCALING_BELOW` | number |  |
| `THROTTLE_RF_PRIORITY_ABOVE` | number |  |
| `THROTTLE_RF_ILVL_SCALING_ABOVE` | number |  |
| `THROTTLE_DF_MAX_ITEM_LEVEL` | number |  |
| `THROTTLE_DF_BEST_PRIORITY` | number |  |

### SocialQueueGroupInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `canJoin` | bool |  |
| `numQueues` | number |  |
| `needTank` | bool |  |
| `needHealer` | bool |  |
| `needDamage` | bool |  |
| `isSoloQueueParty` | bool |  |
| `questSessionActive` | bool |  |
| `leaderGUID` | WOWGUID |  |

### SocialQueueGroupQueueInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `clientID` | number |  |
| `eligible` | bool |  |
| `needTank` | bool |  |
| `needHealer` | bool |  |
| `needDamage` | bool |  |
| `isAutoAccept` | bool |  |
| `queueData` | QueueSpecificInfo |  |

### SocialQueuePlayerInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `guid` | WOWGUID |  |
| `clubId` | ClubId? |  |

