# PlayerMentorship (`C_PlayerMentorship`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_PlayerMentorship.GetMentorLevelRequirement()` | level | ✅ | ✅ |  |
| `C_PlayerMentorship.GetMentorRequirements()` | achievementIDs, optionalAchievementIDs, optionalCompleteAtLeastCount | ✅ | ✅ |  |
| `C_PlayerMentorship.GetMentorshipStatus(playerLocation)` | status | ✅ | ✅ |  |
| `C_PlayerMentorship.IsActivePlayerConsideredNewcomer()` | isConsideredNewcomer | ✅ | ✅ |  |
| `C_PlayerMentorship.IsMentorRestricted()` | isRestricted | ✅ | ✅ |  |

### Signatures

#### C_PlayerMentorship.GetMentorLevelRequirement
```lua
C_PlayerMentorship.GetMentorLevelRequirement() -> level: number?
```

#### C_PlayerMentorship.GetMentorRequirements
```lua
C_PlayerMentorship.GetMentorRequirements() -> achievementIDs: number[], optionalAchievementIDs: number[], optionalCompleteAtLeastCount: number
```

#### C_PlayerMentorship.GetMentorshipStatus
```lua
C_PlayerMentorship.GetMentorshipStatus(playerLocation: PlayerLocationMixin) -> status: PlayerMentorshipStatus
```
Flags: secret args only when untainted

#### C_PlayerMentorship.IsActivePlayerConsideredNewcomer
```lua
C_PlayerMentorship.IsActivePlayerConsideredNewcomer() -> isConsideredNewcomer: bool
```

#### C_PlayerMentorship.IsMentorRestricted
```lua
C_PlayerMentorship.IsMentorRestricted() -> isRestricted: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `MENTORSHIP_STATUS_CHANGED` |  | ✅ | ✅ |  |
| `NEWCOMER_GRADUATION` |  | ✅ | ✅ |  |

