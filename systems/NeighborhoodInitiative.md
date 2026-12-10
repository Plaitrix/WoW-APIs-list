# NeighborhoodInitiative (`C_NeighborhoodInitiative`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_NeighborhoodInitiative.AddTrackedInitiativeTask(initiativeTaskID)` |  | ✅ | ✅ |  |
| `C_NeighborhoodInitiative.GetActiveNeighborhood()` | neighborhoodGUID | ✅ | ✅ |  |
| `C_NeighborhoodInitiative.GetAvailableHouseXP()` | availabeXP | ✅ | ✅ |  |
| `C_NeighborhoodInitiative.GetInitiativeActivityLogInfo()` | info | ✅ | ✅ |  |
| `C_NeighborhoodInitiative.GetInitiativeTaskChatLink(initiativeTaskID)` | link | ✅ | ✅ |  |
| `C_NeighborhoodInitiative.GetInitiativeTaskInfo(initiativeTaskID)` | info | ✅ | ✅ |  |
| `C_NeighborhoodInitiative.GetInitiativeTaskRewardScaling(taskID, numItems)` | scaledAmount | ✅ | ✅ |  |
| `C_NeighborhoodInitiative.GetNeighborhoodInitiativeInfo()` | info | ✅ | ✅ |  |
| `C_NeighborhoodInitiative.GetRequiredLevel()` | reqLevel | ✅ | ✅ |  |
| `C_NeighborhoodInitiative.GetTrackedInitiativeTasks()` | trackedInitiativeTasks | ✅ | ✅ |  |
| `C_NeighborhoodInitiative.IsInitiativeEnabled()` | enabled | ✅ | ✅ |  |
| `C_NeighborhoodInitiative.IsPlayerInNeighborhoodGroup()` | inValidGroup | ✅ | ✅ |  |
| `C_NeighborhoodInitiative.IsViewingActiveNeighborhood()` | isViewingActiveNeighborhood | ✅ | ✅ |  |
| `C_NeighborhoodInitiative.PlayerHasInitiativeAccess()` | success | ✅ | ✅ |  |
| `C_NeighborhoodInitiative.PlayerMeetsRequiredLevel()` | success | ✅ | ✅ |  |
| `C_NeighborhoodInitiative.RemoveTrackedInitiativeTask(initiativeTaskID)` |  | ✅ | ✅ |  |
| `C_NeighborhoodInitiative.RequestInitiativeActivityLog()` |  | ✅ | ✅ |  |
| `C_NeighborhoodInitiative.RequestNeighborhoodInitiativeInfo()` |  | ✅ | ✅ |  |
| `C_NeighborhoodInitiative.SetActiveNeighborhood(neighborhoodGUID)` |  | ✅ | ✅ |  |
| `C_NeighborhoodInitiative.SetViewingNeighborhood(neighborhoodGUID)` |  | ✅ | ✅ |  |

### Signatures

#### C_NeighborhoodInitiative.AddTrackedInitiativeTask
```lua
C_NeighborhoodInitiative.AddTrackedInitiativeTask(initiativeTaskID: number)
```
Flags: secret args only when untainted

#### C_NeighborhoodInitiative.GetActiveNeighborhood
```lua
C_NeighborhoodInitiative.GetActiveNeighborhood() -> neighborhoodGUID: WOWGUID
```

#### C_NeighborhoodInitiative.GetAvailableHouseXP
```lua
C_NeighborhoodInitiative.GetAvailableHouseXP() -> availabeXP: number
```

#### C_NeighborhoodInitiative.GetInitiativeActivityLogInfo
```lua
C_NeighborhoodInitiative.GetInitiativeActivityLogInfo() -> info: InitiativeActivityLogInfo?
```

#### C_NeighborhoodInitiative.GetInitiativeTaskChatLink
```lua
C_NeighborhoodInitiative.GetInitiativeTaskChatLink(initiativeTaskID: number) -> link: cstring
```
Flags: secret args only when untainted

#### C_NeighborhoodInitiative.GetInitiativeTaskInfo
```lua
C_NeighborhoodInitiative.GetInitiativeTaskInfo(initiativeTaskID: number) -> info: InitiativeTaskInfo?
```
Flags: secret args only when untainted

#### C_NeighborhoodInitiative.GetInitiativeTaskRewardScaling
```lua
C_NeighborhoodInitiative.GetInitiativeTaskRewardScaling(taskID: number, numItems: number) -> scaledAmount: number
```
Flags: secret args only when untainted

#### C_NeighborhoodInitiative.GetNeighborhoodInitiativeInfo
```lua
C_NeighborhoodInitiative.GetNeighborhoodInitiativeInfo() -> info: NeighborhoodInitiativeInfo?
```

#### C_NeighborhoodInitiative.GetRequiredLevel
```lua
C_NeighborhoodInitiative.GetRequiredLevel() -> reqLevel: number
```

#### C_NeighborhoodInitiative.GetTrackedInitiativeTasks
```lua
C_NeighborhoodInitiative.GetTrackedInitiativeTasks() -> trackedInitiativeTasks: InitiativeTasksTracked
```

#### C_NeighborhoodInitiative.IsInitiativeEnabled
```lua
C_NeighborhoodInitiative.IsInitiativeEnabled() -> enabled: bool
```

#### C_NeighborhoodInitiative.IsPlayerInNeighborhoodGroup
```lua
C_NeighborhoodInitiative.IsPlayerInNeighborhoodGroup() -> inValidGroup: bool
```

#### C_NeighborhoodInitiative.IsViewingActiveNeighborhood
```lua
C_NeighborhoodInitiative.IsViewingActiveNeighborhood() -> isViewingActiveNeighborhood: bool
```

#### C_NeighborhoodInitiative.PlayerHasInitiativeAccess
```lua
C_NeighborhoodInitiative.PlayerHasInitiativeAccess() -> success: bool
```

#### C_NeighborhoodInitiative.PlayerMeetsRequiredLevel
```lua
C_NeighborhoodInitiative.PlayerMeetsRequiredLevel() -> success: bool
```

#### C_NeighborhoodInitiative.RemoveTrackedInitiativeTask
```lua
C_NeighborhoodInitiative.RemoveTrackedInitiativeTask(initiativeTaskID: number)
```
Flags: secret args only when untainted

#### C_NeighborhoodInitiative.RequestInitiativeActivityLog
```lua
C_NeighborhoodInitiative.RequestInitiativeActivityLog()
```

#### C_NeighborhoodInitiative.RequestNeighborhoodInitiativeInfo
```lua
C_NeighborhoodInitiative.RequestNeighborhoodInitiativeInfo()
```

#### C_NeighborhoodInitiative.SetActiveNeighborhood
```lua
C_NeighborhoodInitiative.SetActiveNeighborhood(neighborhoodGUID: WOWGUID)
```
Flags: secret args only when untainted

#### C_NeighborhoodInitiative.SetViewingNeighborhood
```lua
C_NeighborhoodInitiative.SetViewingNeighborhood(neighborhoodGUID: WOWGUID)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `INITIATIVE_ACTIVITY_LOG_UPDATED` |  | ✅ | ✅ |  |
| `INITIATIVE_COMPLETED` | initiativeTitle | ✅ | ✅ |  |
| `INITIATIVE_TASKS_TRACKED_LIST_CHANGED` | initiativeTaskID, added | ✅ | ✅ |  |
| `INITIATIVE_TASKS_TRACKED_UPDATED` |  | ✅ | ✅ | unique |
| `INITIATIVE_TASK_COMPLETED` | taskName | ✅ | ✅ |  |
| `NEIGHBORHOOD_INITIATIVE_UPDATED` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### InitiativeActivityLogEntry (Structure)
| Field | Type | Notes |
|---|---|---|
| `taskID` | number |  |
| `playerName` | string |  |
| `taskName` | cstring |  |
| `completionTime` | time_t |  |
| `amount` | number |  |

### InitiativeActivityLogInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `isLoaded` | bool |  |
| `neighborhoodGUID` | WOWGUID |  |
| `nextUpdateTime` | time_t |  |
| `taskActivity` | InitiativeActivityLogEntry[] |  |

### InitiativeMilestoneInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `milestoneOrderIndex` | number |  |
| `requiredContributionAmount` | number |  |
| `rewards` | InitiativeMilestoneRewardInfo[] |  |

### InitiativeMilestoneRewardInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `title` | string |  |
| `description` | string |  |
| `decorID` | number |  |
| `decorQuantity` | number |  |
| `favor` | number |  |
| `money` | WOWMONEY |  |
| `rewardQuestID` | number |  |

### InitiativeTaskInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `taskName` | cstring |  |
| `description` | string |  |
| `progressContributionAmount` | number |  |
| `tracked` | bool |  |
| `supersedes` | number |  |
| `timesCompleted` | number |  |
| `completed` | bool |  |
| `inProgress` | bool |  |
| `taskType` | NeighborhoodInitiativeTaskType |  |
| `sortOrder` | number |  |
| `rewardQuestID` | number |  |
| `requirementsList` | CriteriaRequirement[] |  |
| `criteriaList` | CriteriaRequiredValue[] |  |

### InitiativeTasksTracked (Structure)
| Field | Type | Notes |
|---|---|---|
| `trackedIDs` | number[] |  |

### NeighborhoodInitiativeInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `isLoaded` | bool |  |
| `neighborhoodGUID` | WOWGUID |  |
| `initiativeID` | number |  |
| `currentCycleID` | number |  |
| `progressRequired` | number |  |
| `currentProgress` | number |  |
| `playerTotalContribution` | number |  |
| `duration` | time_t |  |
| `tasks` | InitiativeTaskInfo[] |  |
| `milestones` | InitiativeMilestoneInfo[] |  |
| `title` | string |  |
| `description` | string |  |

