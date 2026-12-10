# AchievementTelemetry (`C_AchievementTelemetry`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_AchievementTelemetry.LinkAchievementInClub(achievementID)` |  | ✅ | ✅ | restricted |
| `C_AchievementTelemetry.LinkAchievementInWhisper(achievementID)` |  | ✅ | ✅ | restricted |
| `C_AchievementTelemetry.ShowAchievements()` |  | ✅ | ✅ |  |

### Signatures

#### C_AchievementTelemetry.LinkAchievementInClub
```lua
C_AchievementTelemetry.LinkAchievementInClub(achievementID: number)
```
Flags: restricted, secret args only when untainted

#### C_AchievementTelemetry.LinkAchievementInWhisper
```lua
C_AchievementTelemetry.LinkAchievementInWhisper(achievementID: number)
```
Flags: restricted, secret args only when untainted

#### C_AchievementTelemetry.ShowAchievements
```lua
C_AchievementTelemetry.ShowAchievements()
```

