# EncounterTimeline (`C_EncounterTimeline`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_EncounterTimeline.AddEditModeEvents()` | loopTimerDuration | ✅ | ✅ |  |
| `C_EncounterTimeline.AddScriptEvent(eventInfo)` | eventID | ✅ | ✅ | no secret args |
| `C_EncounterTimeline.CancelAllScriptEvents()` |  | ✅ | ✅ |  |
| `C_EncounterTimeline.CancelEditModeEvents()` |  | ✅ | ✅ |  |
| `C_EncounterTimeline.CancelScriptEvent(eventID)` |  | ✅ | ✅ | no secret args |
| `C_EncounterTimeline.FinishScriptEvent(eventID)` |  | ✅ | ✅ | no secret args |
| `C_EncounterTimeline.GetCurrentTime()` | currentTime | ✅ | ✅ |  |
| `C_EncounterTimeline.GetEventColor(eventID, [overrideTrigger])` | color | ✅ | ✅ | no secret args |
| `C_EncounterTimeline.GetEventCountBySource(source)` | count | ✅ | ✅ |  |
| `C_EncounterTimeline.GetEventHighlightTime()` | highlightTime | ✅ | ✅ |  |
| `C_EncounterTimeline.GetEventInfo(eventID)` | info | ✅ | ✅ | no secret args |
| `C_EncounterTimeline.GetEventList()` | events | ✅ | ✅ |  |
| `C_EncounterTimeline.GetEventState(eventID)` | state | ✅ | ✅ | no secret args |
| `C_EncounterTimeline.GetEventTimeElapsed(eventID)` | timeElapsed | ✅ | ✅ | no secret args |
| `C_EncounterTimeline.GetEventTimeRemaining(eventID)` | timeRemaining | ✅ | ✅ | no secret args |
| `C_EncounterTimeline.GetEventTimer(eventID)` | duration | ✅ | ✅ | no secret args |
| `C_EncounterTimeline.GetEventTrack(eventID)` | track, trackSortIndex | ✅ | ✅ | no secret args |
| `C_EncounterTimeline.GetSortedEventList([maxEventCount], [maxEventDuration], excludeTerminalStates, excludeHiddenEvents)` | events | ✅ | ✅ | no secret args |
| `C_EncounterTimeline.GetTrackInfo(track)` | trackInfo | ✅ | ✅ | no secret args |
| `C_EncounterTimeline.GetTrackList()` | tracks | ✅ | ✅ |  |
| `C_EncounterTimeline.GetTrackMaxEventDuration(track)` | maxEventDuration | ✅ | ✅ | no secret args |
| `C_EncounterTimeline.GetTrackType(track)` | trackType | ✅ | ✅ | no secret args |
| `C_EncounterTimeline.GetViewType()` | viewType | ✅ | ✅ |  |
| `C_EncounterTimeline.HasActiveEvents()` | hasActiveEvents | ✅ | ✅ |  |
| `C_EncounterTimeline.HasAnyEvents()` | hasAnyEvents | ✅ | ✅ |  |
| `C_EncounterTimeline.HasPausedEvents()` | hasPausedEvents | ✅ | ✅ |  |
| `C_EncounterTimeline.HasVisibleEvents()` | hasVisibleEvents | ✅ | ✅ |  |
| `C_EncounterTimeline.IsEventBlocked(eventID)` | blocked | ✅ | ✅ | no secret args |
| `C_EncounterTimeline.IsFeatureAvailable()` | isAvailable | ✅ | ✅ |  |
| `C_EncounterTimeline.IsFeatureEnabled()` | isAvailableAndEnabled | ✅ | ✅ |  |
| `C_EncounterTimeline.PauseScriptEvent(eventID)` |  | ✅ | ✅ | no secret args |
| `C_EncounterTimeline.ResumeScriptEvent(eventID)` |  | ✅ | ✅ | no secret args |
| `C_EncounterTimeline.SetEventIconTextures(eventID, includeIcons, textures)` |  | ✅ | ✅ |  |
| `C_EncounterTimeline.SetViewType(viewType)` |  | ✅ | ✅ | no secret args |

### Signatures

#### C_EncounterTimeline.AddEditModeEvents
> Adds a predefined set of events to the timeline for display in Edit Mode.
```lua
C_EncounterTimeline.AddEditModeEvents() -> loopTimerDuration: Seconds
```

#### C_EncounterTimeline.AddScriptEvent
> Adds a custom event to the timeline.
```lua
C_EncounterTimeline.AddScriptEvent(eventInfo: EncounterTimelineScriptEventRequest) -> eventID: EncounterTimelineEventID
```
Flags: no secret args

#### C_EncounterTimeline.CancelAllScriptEvents
> Cancels all custom timeline events, removing them from the timeline.
```lua
C_EncounterTimeline.CancelAllScriptEvents()
```

#### C_EncounterTimeline.CancelEditModeEvents
> Removes all Edit Mode events from the timeline.
```lua
C_EncounterTimeline.CancelEditModeEvents()
```

#### C_EncounterTimeline.CancelScriptEvent
> Cancels a custom timeline event, removing it from the timeline.
```lua
C_EncounterTimeline.CancelScriptEvent(eventID: EncounterTimelineEventID)
```
Flags: no secret args

#### C_EncounterTimeline.FinishScriptEvent
> Finishes a custom timeline event, removing it from the timeline.
```lua
C_EncounterTimeline.FinishScriptEvent(eventID: EncounterTimelineEventID)
```
Flags: no secret args

#### C_EncounterTimeline.GetCurrentTime
> Returns the current timestamp used for rendering the timeline display.
```lua
C_EncounterTimeline.GetCurrentTime() -> currentTime: Seconds
```

#### C_EncounterTimeline.GetEventColor
> Returns the current color used to render timeline event.
```lua
C_EncounterTimeline.GetEventColor(eventID: EncounterTimelineEventID, overrideTrigger: EncounterEventColorTrigger?) -> color: ColorMixin
```
Flags: no secret args

#### C_EncounterTimeline.GetEventCountBySource
> Returns the number of present events in the timeline by their source type.
```lua
C_EncounterTimeline.GetEventCountBySource(source: EncounterTimelineEventSource) -> count: number
```
Flags: secret args only when untainted

#### C_EncounterTimeline.GetEventHighlightTime
> Returns the duration at which timeline events will be highlighted for imminency.
```lua
C_EncounterTimeline.GetEventHighlightTime() -> highlightTime: Seconds
```

#### C_EncounterTimeline.GetEventInfo
> Returns information about a timeline event. This data is generally expected to be static for the lifetime of an event.
```lua
C_EncounterTimeline.GetEventInfo(eventID: EncounterTimelineEventID) -> info: EncounterTimelineEventInfo
```
Flags: no secret args

#### C_EncounterTimeline.GetEventList
> Returns an unsorted list of event IDs present in the timeline.
```lua
C_EncounterTimeline.GetEventList() -> events: EncounterTimelineEventID[]
```

#### C_EncounterTimeline.GetEventState
> Returns the current state of a timeline event.
```lua
C_EncounterTimeline.GetEventState(eventID: EncounterTimelineEventID) -> state: EncounterTimelineEventState
```
Flags: no secret args

#### C_EncounterTimeline.GetEventTimeElapsed
> Returns the elapsed duration of a timeline event.
```lua
C_EncounterTimeline.GetEventTimeElapsed(eventID: EncounterTimelineEventID) -> timeElapsed: Seconds
```
Flags: no secret args

#### C_EncounterTimeline.GetEventTimeRemaining
> Returns the remaining duration of a timeline event.
```lua
C_EncounterTimeline.GetEventTimeRemaining(eventID: EncounterTimelineEventID) -> timeRemaining: Seconds
```
Flags: no secret args

#### C_EncounterTimeline.GetEventTimer
> Returns a Duration object that tracks the elapsed duration of a timeline event. This object tracks the range [0, duration] of the event and automatically pauses its progression based on event state.
```lua
C_EncounterTimeline.GetEventTimer(eventID: EncounterTimelineEventID) -> duration: LuaDurationObject?
```
Flags: no secret args

#### C_EncounterTimeline.GetEventTrack
> Returns information about the position of an event on the timeline.
```lua
C_EncounterTimeline.GetEventTrack(eventID: EncounterTimelineEventID) -> track: EncounterTimelineTrack, trackSortIndex: luaIndex?
```
Flags: no secret args

#### C_EncounterTimeline.GetSortedEventList
> Returns a sorted list of event IDs present in the timeline from shortest to longest remaining durations, meeting the requirements of the specified filters.
```lua
C_EncounterTimeline.GetSortedEventList(maxEventCount: number?, maxEventDuration: Seconds?, excludeTerminalStates: bool, excludeHiddenEvents: bool) -> events: EncounterTimelineEventID[]
```
Flags: no secret args

#### C_EncounterTimeline.GetTrackInfo
> Returns information for a single timeline track.
```lua
C_EncounterTimeline.GetTrackInfo(track: EncounterTimelineTrack) -> trackInfo: EncounterTimelineTrackInfo
```
Flags: no secret args

#### C_EncounterTimeline.GetTrackList
> Returns information about all timeline tracks.
```lua
C_EncounterTimeline.GetTrackList() -> tracks: EncounterTimelineTrackInfo[]
```

#### C_EncounterTimeline.GetTrackMaxEventDuration
> Returns the maximum permitted event duration on a single timeline track.
```lua
C_EncounterTimeline.GetTrackMaxEventDuration(track: EncounterTimelineTrack) -> maxEventDuration: Seconds
```
Flags: no secret args

#### C_EncounterTimeline.GetTrackType
> Returns the type of a single timeline track.
```lua
C_EncounterTimeline.GetTrackType(track: EncounterTimelineTrack) -> trackType: EncounterTimelineTrackType
```
Flags: no secret args

#### C_EncounterTimeline.GetViewType
> Returns the current view type of the timeline.
```lua
C_EncounterTimeline.GetViewType() -> viewType: EncounterTimelineViewType
```

#### C_EncounterTimeline.HasActiveEvents
> Returns true if the timeline contains any events in the active state.
```lua
C_EncounterTimeline.HasActiveEvents() -> hasActiveEvents: bool
```

#### C_EncounterTimeline.HasAnyEvents
> Returns true if the timeline contains any events in any state.
```lua
C_EncounterTimeline.HasAnyEvents() -> hasAnyEvents: bool
```

#### C_EncounterTimeline.HasPausedEvents
> Returns true if the timeline contains any events in the paused state.
```lua
C_EncounterTimeline.HasPausedEvents() -> hasPausedEvents: bool
```

#### C_EncounterTimeline.HasVisibleEvents
> Returns true if the timeline contains any events that are on visible tracks.
```lua
C_EncounterTimeline.HasVisibleEvents() -> hasVisibleEvents: bool
```

#### C_EncounterTimeline.IsEventBlocked
> Returns true if the event is in a 'blocked' state, where the cast for this event may not occur due to encounter conditions not being met.
```lua
C_EncounterTimeline.IsEventBlocked(eventID: EncounterTimelineEventID) -> blocked: bool
```
Flags: no secret args

#### C_EncounterTimeline.IsFeatureAvailable
> Returns true if the encounter timeline feature is available on this client.
```lua
C_EncounterTimeline.IsFeatureAvailable() -> isAvailable: bool
```

#### C_EncounterTimeline.IsFeatureEnabled
> Returns true if the encounter timeline feature has been enabled by the player. This function will always return false if the feature is not available.
```lua
C_EncounterTimeline.IsFeatureEnabled() -> isAvailableAndEnabled: bool
```

#### C_EncounterTimeline.PauseScriptEvent
> Pauses a custom timeline event, hiding it from the timeline. A paused event can later be resumed to show it again, or canceled.
```lua
C_EncounterTimeline.PauseScriptEvent(eventID: EncounterTimelineEventID)
```
Flags: no secret args

#### C_EncounterTimeline.ResumeScriptEvent
> Resumes a custom timeline event, showing it on the timeline again if it is currently paused.
```lua
C_EncounterTimeline.ResumeScriptEvent(eventID: EncounterTimelineEventID)
```
Flags: no secret args

#### C_EncounterTimeline.SetEventIconTextures
> Updates a given vector of texture objects to reference art assets for icons associated with an event.
```lua
C_EncounterTimeline.SetEventIconTextures(eventID: EncounterTimelineEventID, includeIcons: EncounterEventIconmask, textures: SimpleTexture[])
```
Flags: secret args only when untainted

#### C_EncounterTimeline.SetViewType
> Changes the view type for the timeline. This adjusts track layouts to be more appropriate for a specific mode and optimizes event processing.
```lua
C_EncounterTimeline.SetViewType(viewType: EncounterTimelineViewType)
```
Flags: no secret args

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ENCOUNTER_TIMELINE_EVENT_ADDED` | eventInfo | ✅ | ✅ |  |
| `ENCOUNTER_TIMELINE_EVENT_BLOCK_STATE_CHANGED` | eventID | ✅ | ✅ | unique |
| `ENCOUNTER_TIMELINE_EVENT_COLOR_CHANGED` | eventID | ✅ | ✅ | unique |
| `ENCOUNTER_TIMELINE_EVENT_HIGHLIGHT` | eventID | ✅ | ✅ | unique |
| `ENCOUNTER_TIMELINE_EVENT_REMOVED` | eventID | ✅ | ✅ | unique |
| `ENCOUNTER_TIMELINE_EVENT_STATE_CHANGED` | eventID | ✅ | ✅ | unique |
| `ENCOUNTER_TIMELINE_EVENT_TRACK_CHANGED` | eventID | ✅ | ✅ | unique |
| `ENCOUNTER_TIMELINE_LAYOUT_UPDATED` |  | ✅ | ✅ |  |
| `ENCOUNTER_TIMELINE_STATE_UPDATED` |  | ✅ | ✅ | unique |
| `ENCOUNTER_TIMELINE_VIEW_ACTIVATED` | viewType | ✅ | ✅ |  |
| `ENCOUNTER_TIMELINE_VIEW_DEACTIVATED` | viewType | ✅ | ✅ |  |

## Tables (enums and structures)

### EncounterTimelineEventFilter (Structure)
| Field | Type | Notes |
|---|---|---|
| `maxEventCount` | number? | Maximum number of sorted events to return. |
| `maxEventDuration` | Seconds? | Maximum duration of sorted events to return. |
| `excludeTerminalStates` | bool | default True; If false, include events that are terminal states such as Canceled or Finished. |
| `excludeHiddenEvents` | bool | default True; If false, include events that should be hidden by user configuration, such as events on long tracks when the user has opted to not show long countdowns. |

### EncounterTimelineEventInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | EncounterTimelineEventID | Instance ID for this event. |
| `source` | EncounterTimelineEventSource | Source that this event came from. |
| `spellName` | string | Spell name associated with this event. For script events, this may instead be the contents of the 'overrideName' field if it wasn't empty. |
| `spellID` | number | Spell ID associated with this event. |
| `iconFileID` | fileID | Icon file ID associated with this event. |
| `duration` | Seconds | Base duration of this event at the point that it was queued onto the timeline. |
| `maxQueueDuration` | Seconds | Hold duration for this event after it reaches the end of the timeline. During this period, the event will sit in the queued track of the timeline until manually finished or this added duration expires. |
| `icons` | EncounterEventIconmask | Bitmask of active icon states for this event. |
| `severity` | EncounterEventSeverity | Severity of this event. |
| `isApproximate` | bool | If true, this event is an approximation and may not occur exactly when the timeline suggests it will. |

### EncounterTimelineScriptEventRequest (Structure)
| Field | Type | Notes |
|---|---|---|
| `spellID` | number |  |
| `iconFileID` | fileID |  |
| `duration` | Seconds |  |
| `maxQueueDuration` | Seconds | default 0 |
| `overrideName` | stringView | default  |
| `icons` | EncounterEventIconmask? |  |
| `severity` | EncounterEventSeverity | default Medium |
| `paused` | bool | default False |

### EncounterTimelineTrackInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | EncounterTimelineTrack |  |
| `type` | EncounterTimelineTrackType |  |
| `minimumDuration` | Seconds? | The exclusive lower bound of durations for events on this track. If zero, this should be treated as an inclusive lower bound. This bound is ignored by the timeline sequence in circumstances where an adjacent Sorted track would exceed its maximum event count, requiring events be pushed 'to the left' by one track. |
| `maximumDuration` | Seconds? | The inclusive upper bound of durations for events on this track. |
| `minimumEventIntroDuration` | Seconds? | Lower duration bound for events that want to transition onto this track from an Indeterminate position. Events below this duration are artificially kept in the indeterminate track state until they can transition into a later track in the timeline sequence. |
| `minimumEventGapDuration` | Seconds? | Minimum duration gap that must exist between two sequential candidate events for this track. If two event durations have a distance under this figure, the later of the two events will be artifically kept in the indeterminate track state until it can transition into a later track in the timeline sequence. |
| `maximumEventCount` | number? | The maximum number of events permitted within this track. This only applies to Sorted tracks. |
| `sortDirection` | EncounterTimelineEventSortDirection? | Sort ordering for events within this track. This only applies to Sorted tracks. |

