# QuestSession (`C_QuestSession`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_QuestSession.CanStart()` | allowed | ✅ | ✅ |  |
| `C_QuestSession.CanStop()` | allowed | ✅ | ✅ |  |
| `C_QuestSession.Exists()` | exists | ✅ | ✅ |  |
| `C_QuestSession.GetAvailableSessionCommand()` | command | ✅ | ✅ |  |
| `C_QuestSession.GetPendingCommand()` | command | ✅ | ✅ |  |
| `C_QuestSession.GetProposedMaxLevelForSession()` | proposedMaxLevel | ✅ | ✅ |  |
| `C_QuestSession.GetSessionBeginDetails()` | details | ✅ | ✅ |  |
| `C_QuestSession.GetSuperTrackedQuest()` | questID | ✅ | ✅ |  |
| `C_QuestSession.HasJoined()` | hasJoined | ✅ | ✅ |  |
| `C_QuestSession.HasPendingCommand()` | hasPendingCommand | ✅ | ✅ |  |
| `C_QuestSession.RequestSessionStart()` |  | ✅ | ✅ |  |
| `C_QuestSession.RequestSessionStop()` |  | ✅ | ✅ |  |
| `C_QuestSession.SendSessionBeginResponse(beginSession)` |  | ✅ | ✅ |  |
| `C_QuestSession.SetQuestIsSuperTracked(questID, superTrack)` |  | ✅ | ✅ |  |

### Signatures

#### C_QuestSession.CanStart
```lua
C_QuestSession.CanStart() -> allowed: bool
```

#### C_QuestSession.CanStop
```lua
C_QuestSession.CanStop() -> allowed: bool
```

#### C_QuestSession.Exists
```lua
C_QuestSession.Exists() -> exists: bool
```

#### C_QuestSession.GetAvailableSessionCommand
```lua
C_QuestSession.GetAvailableSessionCommand() -> command: QuestSessionCommand
```

#### C_QuestSession.GetPendingCommand
```lua
C_QuestSession.GetPendingCommand() -> command: QuestSessionCommand
```

#### C_QuestSession.GetProposedMaxLevelForSession
```lua
C_QuestSession.GetProposedMaxLevelForSession() -> proposedMaxLevel: number
```

#### C_QuestSession.GetSessionBeginDetails
```lua
C_QuestSession.GetSessionBeginDetails() -> details: QuestSessionPlayerDetails?
```

#### C_QuestSession.GetSuperTrackedQuest
```lua
C_QuestSession.GetSuperTrackedQuest() -> questID: number?
```

#### C_QuestSession.HasJoined
```lua
C_QuestSession.HasJoined() -> hasJoined: bool
```

#### C_QuestSession.HasPendingCommand
```lua
C_QuestSession.HasPendingCommand() -> hasPendingCommand: bool
```

#### C_QuestSession.RequestSessionStart
```lua
C_QuestSession.RequestSessionStart()
```

#### C_QuestSession.RequestSessionStop
```lua
C_QuestSession.RequestSessionStop()
```

#### C_QuestSession.SendSessionBeginResponse
```lua
C_QuestSession.SendSessionBeginResponse(beginSession: bool)
```
Flags: secret args only when untainted

#### C_QuestSession.SetQuestIsSuperTracked
```lua
C_QuestSession.SetQuestIsSuperTracked(questID: number, superTrack: bool)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `QUEST_SESSION_CREATED` |  | ✅ | ✅ | unique |
| `QUEST_SESSION_DESTROYED` |  | ✅ | ✅ | unique |
| `QUEST_SESSION_ENABLED_STATE_CHANGED` | enabled | ✅ | ✅ |  |
| `QUEST_SESSION_JOINED` |  | ✅ | ✅ | unique |
| `QUEST_SESSION_LEFT` |  | ✅ | ✅ | unique |
| `QUEST_SESSION_MEMBER_CONFIRM` |  | ✅ | ✅ |  |
| `QUEST_SESSION_MEMBER_START_RESPONSE` | guid, response | ✅ | ✅ |  |
| `QUEST_SESSION_NOTIFICATION` | result, guid | ✅ | ✅ |  |

## Tables (enums and structures)

### QuestSessionPlayerDetails (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `guid` | WOWGUID |  |

