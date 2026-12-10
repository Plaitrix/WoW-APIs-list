# DateAndTime (`C_DateAndTime`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_DateAndTime.AdjustTimeByDays(date, days)` | newDate | ✅ | ✅ |  |
| `C_DateAndTime.AdjustTimeByMinutes(date, minutes)` | newDate | ✅ | ✅ |  |
| `C_DateAndTime.AdjustTimeByMonths(date, months)` | newDate | ✅ | ✅ |  |
| `C_DateAndTime.CompareCalendarTime(lhsCalendarTime, rhsCalendarTime)` | comparison | ✅ | ✅ |  |
| `C_DateAndTime.GetCalendarTimeFromEpoch(epoch)` | date | ✅ | ✅ |  |
| `C_DateAndTime.GetCurrentCalendarTime()` | date | ✅ | ✅ |  |
| `C_DateAndTime.GetSecondsUntilDailyReset()` | seconds | ✅ | ✅ |  |
| `C_DateAndTime.GetSecondsUntilWeeklyReset()` | seconds | ✅ | ✅ |  |
| `C_DateAndTime.GetServerTimeLocal()` | serverTimeLocal | ✅ | ✅ |  |
| `C_DateAndTime.GetWeeklyResetStartTime()` | seconds | ✅ | ✅ |  |
| `C_DateAndTime.IsDayTime()` | isDayTime | ✅ | ✅ |  |

### Signatures

#### C_DateAndTime.AdjustTimeByDays
```lua
C_DateAndTime.AdjustTimeByDays(date: CalendarTime, days: number) -> newDate: CalendarTime
```
Flags: secret args only when untainted

#### C_DateAndTime.AdjustTimeByMinutes
```lua
C_DateAndTime.AdjustTimeByMinutes(date: CalendarTime, minutes: number) -> newDate: CalendarTime
```
Flags: secret args only when untainted

#### C_DateAndTime.AdjustTimeByMonths
```lua
C_DateAndTime.AdjustTimeByMonths(date: CalendarTime, months: number) -> newDate: CalendarTime
```
Flags: secret args only when untainted

#### C_DateAndTime.CompareCalendarTime
```lua
C_DateAndTime.CompareCalendarTime(lhsCalendarTime: CalendarTime, rhsCalendarTime: CalendarTime) -> comparison: number
```
Flags: secret args only when untainted

#### C_DateAndTime.GetCalendarTimeFromEpoch
```lua
C_DateAndTime.GetCalendarTimeFromEpoch(epoch: BigUInteger) -> date: CalendarTime
```
Flags: secret args only when untainted

#### C_DateAndTime.GetCurrentCalendarTime
```lua
C_DateAndTime.GetCurrentCalendarTime() -> date: CalendarTime
```

#### C_DateAndTime.GetSecondsUntilDailyReset
```lua
C_DateAndTime.GetSecondsUntilDailyReset() -> seconds: time_t
```

#### C_DateAndTime.GetSecondsUntilWeeklyReset
```lua
C_DateAndTime.GetSecondsUntilWeeklyReset() -> seconds: time_t
```

#### C_DateAndTime.GetServerTimeLocal
```lua
C_DateAndTime.GetServerTimeLocal() -> serverTimeLocal: time_t
```

#### C_DateAndTime.GetWeeklyResetStartTime
```lua
C_DateAndTime.GetWeeklyResetStartTime() -> seconds: time_t
```

#### C_DateAndTime.IsDayTime
```lua
C_DateAndTime.IsDayTime() -> isDayTime: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `DIEL_CYCLE_CHANGED` | isDayTime | ✅ | ✅ |  |

## Tables (enums and structures)

### TimeEventFlag (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `GlueScreenShortcut` | TimeEventFlag | = 1 |
| `WeeklyReset` | TimeEventFlag | = 2 |
| `GlobalLaunch` | TimeEventFlag | = 4 |

