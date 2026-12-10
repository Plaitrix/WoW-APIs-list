# LobbyMatchmakerInfo (`C_LobbyMatchmakerInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_LobbyMatchmakerInfo.AbandonQueue()` |  | ✅ | ✅ |  |
| `C_LobbyMatchmakerInfo.EnterQueue(playlistEntry)` |  | ✅ | ✅ |  |
| `C_LobbyMatchmakerInfo.GetCurrQueuePlaylistEntry()` | playlistEntry | ✅ | ✅ |  |
| `C_LobbyMatchmakerInfo.GetCurrQueueState()` | queueState | ✅ | ✅ |  |
| `C_LobbyMatchmakerInfo.GetQueueFromMainlineEnabled()` | queueFromMainlineEnabled | ✅ | ✅ |  |
| `C_LobbyMatchmakerInfo.GetQueueStartTime()` | queueStartTime | ✅ | ✅ |  |
| `C_LobbyMatchmakerInfo.IsInQueue()` | isInQueue | ✅ | ✅ |  |
| `C_LobbyMatchmakerInfo.RespondToQueuePop(acceptQueue)` |  | ✅ | ✅ | restricted |

### Signatures

#### C_LobbyMatchmakerInfo.AbandonQueue
```lua
C_LobbyMatchmakerInfo.AbandonQueue()
```

#### C_LobbyMatchmakerInfo.EnterQueue
```lua
C_LobbyMatchmakerInfo.EnterQueue(playlistEntry: PartyPlaylistEntry)
```
Flags: secret args only when untainted

#### C_LobbyMatchmakerInfo.GetCurrQueuePlaylistEntry
```lua
C_LobbyMatchmakerInfo.GetCurrQueuePlaylistEntry() -> playlistEntry: PartyPlaylistEntry
```

#### C_LobbyMatchmakerInfo.GetCurrQueueState
```lua
C_LobbyMatchmakerInfo.GetCurrQueueState() -> queueState: PlunderstormQueueState
```

#### C_LobbyMatchmakerInfo.GetQueueFromMainlineEnabled
```lua
C_LobbyMatchmakerInfo.GetQueueFromMainlineEnabled() -> queueFromMainlineEnabled: bool
```

#### C_LobbyMatchmakerInfo.GetQueueStartTime
```lua
C_LobbyMatchmakerInfo.GetQueueStartTime() -> queueStartTime: number
```

#### C_LobbyMatchmakerInfo.IsInQueue
```lua
C_LobbyMatchmakerInfo.IsInQueue() -> isInQueue: bool
```

#### C_LobbyMatchmakerInfo.RespondToQueuePop
```lua
C_LobbyMatchmakerInfo.RespondToQueuePop(acceptQueue: bool)
```
Flags: restricted, secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `LOBBY_MATCHMAKER_QUEUE_ABANDONED` |  | ✅ | ✅ |  |
| `LOBBY_MATCHMAKER_QUEUE_ERROR` |  | ✅ | ✅ |  |
| `LOBBY_MATCHMAKER_QUEUE_EXPIRED` |  | ✅ | ✅ |  |
| `LOBBY_MATCHMAKER_QUEUE_POPPED` |  | ✅ | ✅ |  |
| `LOBBY_MATCHMAKER_QUEUE_STATUS_UPDATE` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### LobbyMatchmakerQueueInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `isQueueActive` | bool | default False |
| `playlistEntryID` | PartyPlaylistEntry |  |
| `queueState` | PlunderstormQueueState |  |
| `queueStartTime` | number |  |

### PlunderstormQueueState (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | PlunderstormQueueState | = 0 |
| `Queued` | PlunderstormQueueState | = 1 |
| `Proposed` | PlunderstormQueueState | = 2 |
| `Suspended` | PlunderstormQueueState | = 3 |

