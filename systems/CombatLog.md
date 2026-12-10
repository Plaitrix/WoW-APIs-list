# CombatLog (`C_CombatLog`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_CombatLog.ApplyFilterSettings(filterSettings)` |  | ✅ | ✅ | restricted |
| `C_CombatLog.AreFilteredEventsEnabled()` | enabled | ✅ | ✅ |  |
| `C_CombatLog.ClearEntries()` |  | ✅ | ✅ |  |
| `C_CombatLog.DoesObjectMatchFilter(mask, flags)` | matches | ✅ | ✅ |  |
| `C_CombatLog.GetEntryRetentionTime()` | retentionTime | ✅ | ✅ |  |
| `C_CombatLog.GetMessageLimit()` | messageLimit | ✅ | ✅ |  |
| `C_CombatLog.IsCombatLogRestricted()` | restricted | ✅ | ✅ |  |
| `C_CombatLog.RefilterEntries()` |  | ✅ | ✅ |  |
| `C_CombatLog.SetEntryRetentionTime(retentionTime)` |  | ✅ | ✅ |  |
| `C_CombatLog.SetFilteredEventsEnabled(enabled)` |  | ✅ | ✅ |  |
| `C_CombatLog.SetMessageLimit(messageLimit)` |  | ✅ | ✅ |  |

### Signatures

#### C_CombatLog.ApplyFilterSettings
```lua
C_CombatLog.ApplyFilterSettings(filterSettings: LuaValueVariant)
```
Flags: restricted, secret args only when untainted

#### C_CombatLog.AreFilteredEventsEnabled
```lua
C_CombatLog.AreFilteredEventsEnabled() -> enabled: bool
```

#### C_CombatLog.ClearEntries
```lua
C_CombatLog.ClearEntries()
```

#### C_CombatLog.DoesObjectMatchFilter
```lua
C_CombatLog.DoesObjectMatchFilter(mask: CombatLogObject, flags: CombatLogObject) -> matches: bool
```
Flags: secret args only when untainted

#### C_CombatLog.GetEntryRetentionTime
```lua
C_CombatLog.GetEntryRetentionTime() -> retentionTime: number
```

#### C_CombatLog.GetMessageLimit
```lua
C_CombatLog.GetMessageLimit() -> messageLimit: number
```

#### C_CombatLog.IsCombatLogRestricted
```lua
C_CombatLog.IsCombatLogRestricted() -> restricted: bool
```

#### C_CombatLog.RefilterEntries
```lua
C_CombatLog.RefilterEntries()
```

#### C_CombatLog.SetEntryRetentionTime
```lua
C_CombatLog.SetEntryRetentionTime(retentionTime: number)
```
Flags: secret args only when untainted

#### C_CombatLog.SetFilteredEventsEnabled
```lua
C_CombatLog.SetFilteredEventsEnabled(enabled: bool)
```
Flags: secret args only when untainted

#### C_CombatLog.SetMessageLimit
```lua
C_CombatLog.SetMessageLimit(messageLimit: number)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `COMBAT_LOG_ENTRIES_CLEARED` |  | ✅ | ✅ |  |
| `COMBAT_LOG_EVENT` |  | ✅ | ✅ | restricted, callback |
| `COMBAT_LOG_EVENT_UNFILTERED` |  | ✅ | ✅ | restricted, callback |
| `COMBAT_LOG_MESSAGE_LIMIT_CHANGED` | messageLimit | ✅ | ✅ |  |

