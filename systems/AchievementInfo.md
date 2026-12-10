# AchievementInfo (`C_AchievementInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_AchievementInfo.AreGuildAchievementsEnabled()` | enabled | ✅ | ✅ |  |
| `C_AchievementInfo.GetRewardItemID(achievementID)` | rewardItemID | ✅ | ✅ |  |
| `C_AchievementInfo.GetSupercedingAchievements(achievementID)` | supercedingAchievements | ✅ | ✅ |  |
| `C_AchievementInfo.IsGuildAchievement(achievementId)` | isGuild | ✅ | ✅ |  |
| `C_AchievementInfo.IsValidAchievement(achievementId)` | isValidAchievement | ✅ | ✅ |  |
| `C_AchievementInfo.SetPortraitTexture(textureObject)` |  | ✅ | ✅ |  |

### Signatures

#### C_AchievementInfo.AreGuildAchievementsEnabled
```lua
C_AchievementInfo.AreGuildAchievementsEnabled() -> enabled: bool
```

#### C_AchievementInfo.GetRewardItemID
```lua
C_AchievementInfo.GetRewardItemID(achievementID: number) -> rewardItemID: number?
```
Flags: secret args only when untainted

#### C_AchievementInfo.GetSupercedingAchievements
```lua
C_AchievementInfo.GetSupercedingAchievements(achievementID: number) -> supercedingAchievements: number[]
```
Flags: secret args only when untainted

#### C_AchievementInfo.IsGuildAchievement
```lua
C_AchievementInfo.IsGuildAchievement(achievementId: number) -> isGuild: bool
```
Flags: secret args only when untainted

#### C_AchievementInfo.IsValidAchievement
```lua
C_AchievementInfo.IsValidAchievement(achievementId: number) -> isValidAchievement: bool
```
Flags: secret args only when untainted

#### C_AchievementInfo.SetPortraitTexture
```lua
C_AchievementInfo.SetPortraitTexture(textureObject: SimpleTexture)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ACHIEVEMENT_EARNED` | achievementID, alreadyEarned | ✅ | ✅ |  |
| `ACHIEVEMENT_PLAYER_NAME` | achievementID | ✅ | ✅ |  |
| `ACHIEVEMENT_SEARCH_UPDATED` |  | ✅ | ✅ |  |
| `CRITERIA_COMPLETE` | criteriaID | ✅ | ✅ |  |
| `CRITERIA_EARNED` | achievementID, description, achievementAlreadyEarnedOnAccount | ✅ | ✅ |  |
| `CRITERIA_UPDATE` |  | ✅ | ✅ |  |
| `INSPECT_ACHIEVEMENT_READY` | guid | ✅ | ✅ |  |
| `RECEIVED_ACHIEVEMENT_LIST` |  | ✅ | ✅ | unique |
| `RECEIVED_ACHIEVEMENT_MEMBER_LIST` | achievementID | ✅ | ✅ |  |
| `TRACKED_ACHIEVEMENT_LIST_CHANGED` | achievementID, added | ✅ | ✅ |  |
| `TRACKED_ACHIEVEMENT_UPDATE` | achievementID, criteriaID, elapsed, duration | ✅ | ✅ |  |

