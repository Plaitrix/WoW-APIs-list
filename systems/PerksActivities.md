# PerksActivities (`C_PerksActivities`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_PerksActivities.AddTrackedPerksActivity(perksActivityID)` |  | ✅ | ✅ |  |
| `C_PerksActivities.ClearPerksActivitiesPendingCompletion()` |  | ✅ | ✅ |  |
| `C_PerksActivities.GetAllPerksActivityTags()` | tags | ✅ | ✅ |  |
| `C_PerksActivities.GetPerksActivitiesInfo()` | info | ✅ | ✅ |  |
| `C_PerksActivities.GetPerksActivitiesPendingCompletion()` | pending | ✅ | ✅ |  |
| `C_PerksActivities.GetPerksActivityChatLink(perksActivityID)` | link | ✅ | ✅ |  |
| `C_PerksActivities.GetPerksActivityInfo(perksActivityID)` | info | ✅ | ✅ |  |
| `C_PerksActivities.GetPerksUIThemePrefix()` | kitPrefix | ✅ | ✅ |  |
| `C_PerksActivities.GetTrackedPerksActivities()` | trackedPerksActivities | ✅ | ✅ |  |
| `C_PerksActivities.RemoveTrackedPerksActivity(perksActivityID)` |  | ✅ | ✅ |  |

### Signatures

#### C_PerksActivities.AddTrackedPerksActivity
```lua
C_PerksActivities.AddTrackedPerksActivity(perksActivityID: number)
```
Flags: secret args only when untainted

#### C_PerksActivities.ClearPerksActivitiesPendingCompletion
```lua
C_PerksActivities.ClearPerksActivitiesPendingCompletion()
```

#### C_PerksActivities.GetAllPerksActivityTags
```lua
C_PerksActivities.GetAllPerksActivityTags() -> tags: PerksActivityTags
```

#### C_PerksActivities.GetPerksActivitiesInfo
```lua
C_PerksActivities.GetPerksActivitiesInfo() -> info: PerksActivitiesInfo
```

#### C_PerksActivities.GetPerksActivitiesPendingCompletion
```lua
C_PerksActivities.GetPerksActivitiesPendingCompletion() -> pending: PerksActivitiesPending
```

#### C_PerksActivities.GetPerksActivityChatLink
```lua
C_PerksActivities.GetPerksActivityChatLink(perksActivityID: number) -> link: cstring
```
Flags: secret args only when untainted

#### C_PerksActivities.GetPerksActivityInfo
```lua
C_PerksActivities.GetPerksActivityInfo(perksActivityID: number) -> info: PerksActivityInfo?
```
Flags: secret args only when untainted

#### C_PerksActivities.GetPerksUIThemePrefix
```lua
C_PerksActivities.GetPerksUIThemePrefix() -> kitPrefix: string
```

#### C_PerksActivities.GetTrackedPerksActivities
```lua
C_PerksActivities.GetTrackedPerksActivities() -> trackedPerksActivities: PerksActivitiesTracked
```

#### C_PerksActivities.RemoveTrackedPerksActivity
```lua
C_PerksActivities.RemoveTrackedPerksActivity(perksActivityID: number)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `PERKS_ACTIVITIES_TRACKED_LIST_CHANGED` | perksActivityID, added | ✅ | ✅ |  |
| `PERKS_ACTIVITIES_TRACKED_UPDATED` |  | ✅ | ✅ | unique |
| `PERKS_ACTIVITIES_UPDATED` |  | ✅ | ✅ | unique |
| `PERKS_ACTIVITY_COMPLETED` | perksActivityID | ✅ | ✅ |  |

## Tables (enums and structures)

### PerksActivitiesInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `activePerksMonth` | number |  |
| `displayMonthName` | cstring |  |
| `secondsRemaining` | time_t |  |
| `activities` | PerksActivityInfo[] |  |
| `thresholds` | PerksActivityThresholdInfo[] |  |

### PerksActivitiesPending (Structure)
| Field | Type | Notes |
|---|---|---|
| `pendingIDs` | number[] |  |

### PerksActivitiesTracked (Structure)
| Field | Type | Notes |
|---|---|---|
| `trackedIDs` | number[] |  |

### PerksActivityCondition (Structure)
| Field | Type | Notes |
|---|---|---|
| `isMet` | bool |  |
| `text` | cstring |  |
| `uiPriority` | number |  |

### PerksActivityInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `activityName` | cstring |  |
| `description` | string |  |
| `thresholdContributionAmount` | number |  |
| `completed` | bool |  |
| `inProgress` | bool |  |
| `tracked` | bool |  |
| `supersedes` | number |  |
| `uiPriority` | number |  |
| `areAllConditionsMet` | bool |  |
| `conditions` | PerksActivityCondition[] |  |
| `eventName` | cstring? |  |
| `eventStartTime` | time_t? |  |
| `eventEndTime` | time_t? |  |
| `requirementsList` | CriteriaRequirement[] |  |
| `criteriaList` | CriteriaRequiredValue[] |  |
| `tagNames` | string[] |  |

### PerksActivityTags (Structure)
| Field | Type | Notes |
|---|---|---|
| `tagName` | string[] |  |

### PerksActivityThresholdInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `thresholdOrderIndex` | number |  |
| `currencyAwardAmount` | number |  |
| `requiredContributionAmount` | number |  |
| `pendingReward` | bool |  |
| `itemReward` | number? |  |

