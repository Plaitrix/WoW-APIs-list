# EventSchedulerUI (`C_EventScheduler`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_EventScheduler.CanShowEvents()` | canShow | ✅ | ✅ |  |
| `C_EventScheduler.ClearReminder(eventKey)` |  | ✅ | ✅ |  |
| `C_EventScheduler.GetActiveContinentName()` | name | ✅ | ✅ |  |
| `C_EventScheduler.GetEventUiMapID(areaPoiID)` | uiMapID | ✅ | ✅ |  |
| `C_EventScheduler.GetEventZoneName(areaPoiID)` | name | ✅ | ✅ |  |
| `C_EventScheduler.GetOngoingEvents()` | events | ✅ | ✅ |  |
| `C_EventScheduler.GetScheduledEvents()` | events | ✅ | ✅ |  |
| `C_EventScheduler.HasData()` | hasData | ✅ | ✅ |  |
| `C_EventScheduler.HasSavedReminders()` | hasSavedReminders | ✅ | ✅ |  |
| `C_EventScheduler.RequestEvents()` |  | ✅ | ✅ |  |
| `C_EventScheduler.SetReminder(eventKey)` |  | ✅ | ✅ |  |

### Signatures

#### C_EventScheduler.CanShowEvents
> Returns true if there are any events eligible to show for the player.
```lua
C_EventScheduler.CanShowEvents() -> canShow: bool
```

#### C_EventScheduler.ClearReminder
> Clears reminder on a scheduled event. Must use endTime to identify which specific instance in the case of repeating ones.
```lua
C_EventScheduler.ClearReminder(eventKey: string)
```
Flags: secret args only when untainted

#### C_EventScheduler.GetActiveContinentName
> Returns the name of the continent with current events
```lua
C_EventScheduler.GetActiveContinentName() -> name: string
```

#### C_EventScheduler.GetEventUiMapID
> Will try to figure out a UiMap for an areaPOI.
```lua
C_EventScheduler.GetEventUiMapID(areaPoiID: number) -> uiMapID: number?
```
Flags: secret args only when untainted

#### C_EventScheduler.GetEventZoneName
> Will try to figure out a map zone name for an areaPOI
```lua
C_EventScheduler.GetEventZoneName(areaPoiID: number) -> name: string?
```
Flags: secret args only when untainted

#### C_EventScheduler.GetOngoingEvents
> Will request data from the server on a throttle
```lua
C_EventScheduler.GetOngoingEvents() -> events: OngoingEventInfo[]
```

#### C_EventScheduler.GetScheduledEvents
> Will request data from the server on a throttle
```lua
C_EventScheduler.GetScheduledEvents() -> events: ScheduledEventInfo[]
```

#### C_EventScheduler.HasData
> True if the server sent a list, even if the list had 0 events.
```lua
C_EventScheduler.HasData() -> hasData: bool
```

#### C_EventScheduler.HasSavedReminders
> Returns whether there are any event reminders saved. Can include reminders that have expired since set and haven't gotten removed yet. Has to be called after cvars are loaded.
```lua
C_EventScheduler.HasSavedReminders() -> hasSavedReminders: bool
```

#### C_EventScheduler.RequestEvents
> Requests events from the server, subject to throttle
```lua
C_EventScheduler.RequestEvents()
```

#### C_EventScheduler.SetReminder
> Sets reminder on a scheduled event. Must use endTime to identify which specific instance in the case of repeating ones.
```lua
C_EventScheduler.SetReminder(eventKey: string)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `EVENT_SCHEDULER_UPDATE` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### EventDisplayInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `hideTimeLeft` | bool | default False |
| `hideDescription` | bool | default False |
| `overrideAtlas` | textureAtlas? |  |
| `overrideTooltipWidgetSetID` | number? |  |

### OngoingEventInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | number |  |
| `rewardsClaimed` | bool | default False |
| `displayInfo` | EventDisplayInfo |  |

### ScheduledEventInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `eventKey` | string |  |
| `eventID` | number |  |
| `areaPoiID` | number |  |
| `startTime` | time_t |  |
| `endTime` | time_t |  |
| `duration` | time_t |  |
| `hasReminder` | bool | default False |
| `rewardsClaimed` | bool | default False |
| `displayInfo` | EventDisplayInfo |  |

