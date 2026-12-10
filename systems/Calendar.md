# Calendar (`C_Calendar`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Calendar.AddEvent()` |  | ✅ | ✅ | restricted |
| `C_Calendar.AreNamesReady()` | ready | ✅ | ✅ |  |
| `C_Calendar.CanAddEvent()` | canAddEvent | ✅ | ✅ |  |
| `C_Calendar.CanSendInvite()` | canSendInvite | ✅ | ✅ |  |
| `C_Calendar.CloseEvent()` |  | ✅ | ✅ |  |
| `C_Calendar.ContextMenuEventCanComplain(offsetMonths, monthDay, eventIndex)` | canComplain | ✅ | ✅ |  |
| `C_Calendar.ContextMenuEventCanEdit(offsetMonths, monthDay, eventIndex)` | canEdit | ✅ | ✅ |  |
| `C_Calendar.ContextMenuEventCanRemove(offsetMonths, monthDay, eventIndex)` | canRemove | ✅ | ✅ |  |
| `C_Calendar.ContextMenuEventClipboard()` | exists | ✅ | ✅ |  |
| `C_Calendar.ContextMenuEventCopy()` |  | ✅ | ✅ |  |
| `C_Calendar.ContextMenuEventGetCalendarType()` | calendarType | ✅ | ✅ |  |
| `C_Calendar.ContextMenuEventPaste(offsetMonths, monthDay)` |  | ✅ | ✅ |  |
| `C_Calendar.ContextMenuEventRemove()` |  | ✅ | ✅ |  |
| `C_Calendar.ContextMenuEventSignUp()` |  | ✅ | ✅ |  |
| `C_Calendar.ContextMenuGetEventIndex()` | info | ✅ | ✅ |  |
| `C_Calendar.ContextMenuInviteAvailable()` |  | ✅ | ✅ |  |
| `C_Calendar.ContextMenuInviteDecline()` |  | ✅ | ✅ |  |
| `C_Calendar.ContextMenuInviteRemove()` |  | ✅ | ✅ |  |
| `C_Calendar.ContextMenuInviteTentative()` |  | ✅ | ✅ |  |
| `C_Calendar.ContextMenuSelectEvent(offsetMonths, monthDay, eventIndex)` |  | ✅ | ✅ |  |
| `C_Calendar.CreateCommunitySignUpEvent()` |  | ✅ | ✅ |  |
| `C_Calendar.CreateGuildAnnouncementEvent()` |  | ✅ | ✅ |  |
| `C_Calendar.CreateGuildSignUpEvent()` |  | ✅ | ✅ |  |
| `C_Calendar.CreatePlayerEvent()` |  | ✅ | ✅ |  |
| `C_Calendar.EventAvailable()` |  | ✅ | ✅ |  |
| `C_Calendar.EventCanEdit()` | canEdit | ✅ | ✅ |  |
| `C_Calendar.EventClearAutoApprove()` |  | ✅ | ✅ |  |
| `C_Calendar.EventClearLocked()` |  | ✅ | ✅ |  |
| `C_Calendar.EventClearModerator(inviteIndex)` |  | ✅ | ✅ |  |
| `C_Calendar.EventDecline()` |  | ✅ | ✅ |  |
| `C_Calendar.EventGetCalendarType()` | calendarType | ✅ | ✅ |  |
| `C_Calendar.EventGetClubId()` | info | ✅ | ✅ |  |
| `C_Calendar.EventGetInvite(eventIndex)` | info | ✅ | ✅ | secret in chat lockdown |
| `C_Calendar.EventGetInviteResponseTime(eventIndex)` | time | ✅ | ✅ | secret in chat lockdown |
| `C_Calendar.EventGetInviteSortCriterion()` | criterion, reverse | ✅ | ✅ |  |
| `C_Calendar.EventGetSelectedInvite()` | inviteIndex | ✅ | ✅ |  |
| `C_Calendar.EventGetStatusOptions(eventIndex)` | options | ✅ | ✅ |  |
| `C_Calendar.EventGetTextures(eventType)` | textures | ✅ | ✅ |  |
| `C_Calendar.EventGetTypes()` | types | ✅ | ✅ |  |
| `C_Calendar.EventGetTypesDisplayOrdered()` | infos | ✅ | ✅ |  |
| `C_Calendar.EventHasPendingInvite()` | hasPendingInvite | ✅ | ✅ |  |
| `C_Calendar.EventHaveSettingsChanged()` | haveSettingsChanged | ✅ | ✅ |  |
| `C_Calendar.EventInvite(name)` |  | ✅ | ✅ |  |
| `C_Calendar.EventRemoveInvite(inviteIndex)` |  | ✅ | ✅ |  |
| `C_Calendar.EventRemoveInviteByGuid(guid)` |  | ✅ | ✅ |  |
| `C_Calendar.EventSelectInvite(inviteIndex)` |  | ✅ | ✅ |  |
| `C_Calendar.EventSetAutoApprove()` |  | ✅ | ✅ |  |
| `C_Calendar.EventSetClubId([clubId])` |  | ✅ | ✅ |  |
| `C_Calendar.EventSetDate(month, monthDay, year)` |  | ✅ | ✅ |  |
| `C_Calendar.EventSetDescription(description)` |  | ✅ | ✅ |  |
| `C_Calendar.EventSetInviteStatus(eventIndex, status)` |  | ✅ | ✅ |  |
| `C_Calendar.EventSetLocked()` |  | ✅ | ✅ |  |
| `C_Calendar.EventSetModerator(inviteIndex)` |  | ✅ | ✅ |  |
| `C_Calendar.EventSetTextureID(textureIndex)` |  | ✅ | ✅ |  |
| `C_Calendar.EventSetTime(hour, minute)` |  | ✅ | ✅ |  |
| `C_Calendar.EventSetTitle(title)` |  | ✅ | ✅ |  |
| `C_Calendar.EventSetType(typeIndex)` |  | ✅ | ✅ |  |
| `C_Calendar.EventSignUp()` |  | ✅ | ✅ |  |
| `C_Calendar.EventSortInvites(criterion, reverse)` |  | ✅ | ✅ |  |
| `C_Calendar.EventTentative()` |  | ✅ | ✅ |  |
| `C_Calendar.GetClubCalendarEvents(clubId, startTime, endTime)` | events | ✅ | ✅ | secret in chat lockdown |
| `C_Calendar.GetDayEvent(monthOffset, monthDay, index)` | event | ✅ | ✅ | secret in chat lockdown |
| `C_Calendar.GetDefaultGuildFilter()` | info | ✅ | ✅ |  |
| `C_Calendar.GetEventIndex()` | info | ✅ | ✅ |  |
| `C_Calendar.GetEventIndexInfo(eventID, [monthOffset], [monthDay])` | eventIndexInfo | ✅ | ✅ |  |
| `C_Calendar.GetEventInfo()` | info | ✅ | ✅ |  |
| `C_Calendar.GetFirstPendingInvite(offsetMonths, monthDay)` | firstPendingInvite | ✅ | ✅ |  |
| `C_Calendar.GetGuildEventInfo(index)` | info | ✅ | ✅ |  |
| `C_Calendar.GetGuildEventSelectionInfo(index)` | info | ✅ | ✅ |  |
| `C_Calendar.GetHolidayInfo(monthOffset, monthDay, index)` | event | ✅ | ✅ |  |
| `C_Calendar.GetMaxCreateDate()` | maxCreateDate | ✅ | ✅ |  |
| `C_Calendar.GetMinDate()` | minDate | ✅ | ✅ |  |
| `C_Calendar.GetMonthInfo(offsetMonths)` | monthInfo | ✅ | ✅ |  |
| `C_Calendar.GetNextClubId()` | clubId | ✅ | ✅ |  |
| `C_Calendar.GetNumDayEvents(offsetMonths, monthDay)` | numDayEvents | ✅ | ✅ |  |
| `C_Calendar.GetNumGuildEvents()` | numGuildEvents | ✅ | ✅ |  |
| `C_Calendar.GetNumInvites()` | num | ✅ | ✅ |  |
| `C_Calendar.GetNumPendingInvites()` | num | ✅ | ✅ |  |
| `C_Calendar.GetRaidInfo(offsetMonths, monthDay, eventIndex)` | info | ✅ | ✅ |  |
| `C_Calendar.IsActionPending()` | actionPending | ✅ | ✅ |  |
| `C_Calendar.IsEventOpen()` | isOpen | ✅ | ✅ |  |
| `C_Calendar.MassInviteCommunity(clubId, minLevel, maxLevel, [maxRankOrder])` |  | ✅ | ✅ |  |
| `C_Calendar.MassInviteGuild(minLevel, maxLevel, maxRankOrder)` |  | ✅ | ✅ |  |
| `C_Calendar.OpenCalendar()` |  | ✅ | ✅ |  |
| `C_Calendar.OpenEvent(offsetMonths, monthDay, index)` | success | ✅ | ✅ |  |
| `C_Calendar.RemoveEvent()` |  | ✅ | ✅ |  |
| `C_Calendar.SetAbsMonth(month, year)` |  | ✅ | ✅ |  |
| `C_Calendar.SetMonth(offsetMonths)` |  | ✅ | ✅ |  |
| `C_Calendar.SetNextClubId([clubId])` |  | ✅ | ✅ |  |
| `C_Calendar.UpdateEvent()` |  | ✅ | ✅ | restricted |

### Signatures

#### C_Calendar.AddEvent
```lua
C_Calendar.AddEvent()
```
Flags: restricted

#### C_Calendar.AreNamesReady
```lua
C_Calendar.AreNamesReady() -> ready: bool
```

#### C_Calendar.CanAddEvent
```lua
C_Calendar.CanAddEvent() -> canAddEvent: bool
```

#### C_Calendar.CanSendInvite
```lua
C_Calendar.CanSendInvite() -> canSendInvite: bool
```

#### C_Calendar.CloseEvent
```lua
C_Calendar.CloseEvent()
```

#### C_Calendar.ContextMenuEventCanComplain
```lua
C_Calendar.ContextMenuEventCanComplain(offsetMonths: number, monthDay: luaIndex, eventIndex: luaIndex) -> canComplain: bool
```
Flags: secret args only when untainted

#### C_Calendar.ContextMenuEventCanEdit
```lua
C_Calendar.ContextMenuEventCanEdit(offsetMonths: number, monthDay: luaIndex, eventIndex: luaIndex) -> canEdit: bool
```
Flags: secret args only when untainted

#### C_Calendar.ContextMenuEventCanRemove
```lua
C_Calendar.ContextMenuEventCanRemove(offsetMonths: number, monthDay: luaIndex, eventIndex: luaIndex) -> canRemove: bool
```
Flags: secret args only when untainted

#### C_Calendar.ContextMenuEventClipboard
```lua
C_Calendar.ContextMenuEventClipboard() -> exists: bool
```

#### C_Calendar.ContextMenuEventCopy
```lua
C_Calendar.ContextMenuEventCopy()
```

#### C_Calendar.ContextMenuEventGetCalendarType
```lua
C_Calendar.ContextMenuEventGetCalendarType() -> calendarType: string?
```

#### C_Calendar.ContextMenuEventPaste
```lua
C_Calendar.ContextMenuEventPaste(offsetMonths: number, monthDay: luaIndex)
```
Flags: secret args only when untainted

#### C_Calendar.ContextMenuEventRemove
```lua
C_Calendar.ContextMenuEventRemove()
```

#### C_Calendar.ContextMenuEventSignUp
```lua
C_Calendar.ContextMenuEventSignUp()
```

#### C_Calendar.ContextMenuGetEventIndex
```lua
C_Calendar.ContextMenuGetEventIndex() -> info: CalendarEventIndexInfo
```

#### C_Calendar.ContextMenuInviteAvailable
```lua
C_Calendar.ContextMenuInviteAvailable()
```

#### C_Calendar.ContextMenuInviteDecline
```lua
C_Calendar.ContextMenuInviteDecline()
```

#### C_Calendar.ContextMenuInviteRemove
```lua
C_Calendar.ContextMenuInviteRemove()
```

#### C_Calendar.ContextMenuInviteTentative
```lua
C_Calendar.ContextMenuInviteTentative()
```

#### C_Calendar.ContextMenuSelectEvent
```lua
C_Calendar.ContextMenuSelectEvent(offsetMonths: number, monthDay: luaIndex, eventIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_Calendar.CreateCommunitySignUpEvent
```lua
C_Calendar.CreateCommunitySignUpEvent()
```

#### C_Calendar.CreateGuildAnnouncementEvent
```lua
C_Calendar.CreateGuildAnnouncementEvent()
```

#### C_Calendar.CreateGuildSignUpEvent
```lua
C_Calendar.CreateGuildSignUpEvent()
```

#### C_Calendar.CreatePlayerEvent
```lua
C_Calendar.CreatePlayerEvent()
```

#### C_Calendar.EventAvailable
```lua
C_Calendar.EventAvailable()
```

#### C_Calendar.EventCanEdit
```lua
C_Calendar.EventCanEdit() -> canEdit: bool
```

#### C_Calendar.EventClearAutoApprove
```lua
C_Calendar.EventClearAutoApprove()
```

#### C_Calendar.EventClearLocked
```lua
C_Calendar.EventClearLocked()
```

#### C_Calendar.EventClearModerator
```lua
C_Calendar.EventClearModerator(inviteIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_Calendar.EventDecline
```lua
C_Calendar.EventDecline()
```

#### C_Calendar.EventGetCalendarType
```lua
C_Calendar.EventGetCalendarType() -> calendarType: string?
```

#### C_Calendar.EventGetClubId
```lua
C_Calendar.EventGetClubId() -> info: ClubId?
```

#### C_Calendar.EventGetInvite
```lua
C_Calendar.EventGetInvite(eventIndex: luaIndex) -> info: CalendarEventInviteInfo
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_Calendar.EventGetInviteResponseTime
```lua
C_Calendar.EventGetInviteResponseTime(eventIndex: luaIndex) -> time: CalendarTime
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_Calendar.EventGetInviteSortCriterion
```lua
C_Calendar.EventGetInviteSortCriterion() -> criterion: string, reverse: bool
```

#### C_Calendar.EventGetSelectedInvite
```lua
C_Calendar.EventGetSelectedInvite() -> inviteIndex: luaIndex?
```

#### C_Calendar.EventGetStatusOptions
```lua
C_Calendar.EventGetStatusOptions(eventIndex: luaIndex) -> options: CalendarEventStatusOption[]
```
Flags: secret args only when untainted

#### C_Calendar.EventGetTextures
```lua
C_Calendar.EventGetTextures(eventType: CalendarEventType) -> textures: CalendarEventTextureInfo[]
```
Flags: secret args only when untainted

#### C_Calendar.EventGetTypes
```lua
C_Calendar.EventGetTypes() -> types: string[]
```

#### C_Calendar.EventGetTypesDisplayOrdered
```lua
C_Calendar.EventGetTypesDisplayOrdered() -> infos: CalendarEventTypeDisplayInfo[]
```

#### C_Calendar.EventHasPendingInvite
```lua
C_Calendar.EventHasPendingInvite() -> hasPendingInvite: bool
```

#### C_Calendar.EventHaveSettingsChanged
```lua
C_Calendar.EventHaveSettingsChanged() -> haveSettingsChanged: bool
```

#### C_Calendar.EventInvite
```lua
C_Calendar.EventInvite(name: cstring)
```
Flags: secret args only when untainted

#### C_Calendar.EventRemoveInvite
```lua
C_Calendar.EventRemoveInvite(inviteIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_Calendar.EventRemoveInviteByGuid
```lua
C_Calendar.EventRemoveInviteByGuid(guid: WOWGUID)
```
Flags: secret args only when untainted

#### C_Calendar.EventSelectInvite
```lua
C_Calendar.EventSelectInvite(inviteIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_Calendar.EventSetAutoApprove
```lua
C_Calendar.EventSetAutoApprove()
```

#### C_Calendar.EventSetClubId
```lua
C_Calendar.EventSetClubId(clubId: ClubId?)
```
Flags: secret args only when untainted

#### C_Calendar.EventSetDate
```lua
C_Calendar.EventSetDate(month: luaIndex, monthDay: luaIndex, year: number)
```
Flags: secret args only when untainted

#### C_Calendar.EventSetDescription
```lua
C_Calendar.EventSetDescription(description: cstring)
```
Flags: secret args only when untainted

#### C_Calendar.EventSetInviteStatus
```lua
C_Calendar.EventSetInviteStatus(eventIndex: luaIndex, status: CalendarStatus)
```
Flags: secret args only when untainted

#### C_Calendar.EventSetLocked
```lua
C_Calendar.EventSetLocked()
```

#### C_Calendar.EventSetModerator
```lua
C_Calendar.EventSetModerator(inviteIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_Calendar.EventSetTextureID
```lua
C_Calendar.EventSetTextureID(textureIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_Calendar.EventSetTime
```lua
C_Calendar.EventSetTime(hour: number, minute: number)
```
Flags: secret args only when untainted

#### C_Calendar.EventSetTitle
```lua
C_Calendar.EventSetTitle(title: cstring)
```
Flags: secret args only when untainted

#### C_Calendar.EventSetType
```lua
C_Calendar.EventSetType(typeIndex: CalendarEventType)
```
Flags: secret args only when untainted

#### C_Calendar.EventSignUp
```lua
C_Calendar.EventSignUp()
```

#### C_Calendar.EventSortInvites
```lua
C_Calendar.EventSortInvites(criterion: cstring, reverse: bool)
```
Flags: secret args only when untainted

#### C_Calendar.EventTentative
```lua
C_Calendar.EventTentative()
```

#### C_Calendar.GetClubCalendarEvents
```lua
C_Calendar.GetClubCalendarEvents(clubId: ClubId, startTime: CalendarTime, endTime: CalendarTime) -> events: CalendarDayEvent[]
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_Calendar.GetDayEvent
```lua
C_Calendar.GetDayEvent(monthOffset: number, monthDay: luaIndex, index: luaIndex) -> event: CalendarDayEvent
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_Calendar.GetDefaultGuildFilter
```lua
C_Calendar.GetDefaultGuildFilter() -> info: CalendarGuildFilterInfo
```

#### C_Calendar.GetEventIndex
```lua
C_Calendar.GetEventIndex() -> info: CalendarEventIndexInfo
```

#### C_Calendar.GetEventIndexInfo
```lua
C_Calendar.GetEventIndexInfo(eventID: CalendarEventID, monthOffset: number?, monthDay: number?) -> eventIndexInfo: CalendarEventIndexInfo?
```
Flags: secret args only when untainted

#### C_Calendar.GetEventInfo
```lua
C_Calendar.GetEventInfo() -> info: CalendarEventInfo
```

#### C_Calendar.GetFirstPendingInvite
```lua
C_Calendar.GetFirstPendingInvite(offsetMonths: number, monthDay: luaIndex) -> firstPendingInvite: luaIndex?
```
Flags: secret args only when untainted

#### C_Calendar.GetGuildEventInfo
```lua
C_Calendar.GetGuildEventInfo(index: luaIndex) -> info: CalendarGuildEventInfo
```
Flags: secret args only when untainted

#### C_Calendar.GetGuildEventSelectionInfo
```lua
C_Calendar.GetGuildEventSelectionInfo(index: luaIndex) -> info: CalendarEventIndexInfo
```
Flags: secret args only when untainted

#### C_Calendar.GetHolidayInfo
```lua
C_Calendar.GetHolidayInfo(monthOffset: number, monthDay: luaIndex, index: luaIndex) -> event: CalendarHolidayInfo
```
Flags: secret args only when untainted

#### C_Calendar.GetMaxCreateDate
```lua
C_Calendar.GetMaxCreateDate() -> maxCreateDate: CalendarTime
```

#### C_Calendar.GetMinDate
```lua
C_Calendar.GetMinDate() -> minDate: CalendarTime
```

#### C_Calendar.GetMonthInfo
```lua
C_Calendar.GetMonthInfo(offsetMonths: number) -> monthInfo: CalendarMonthInfo
```
Flags: secret args only when untainted

#### C_Calendar.GetNextClubId
```lua
C_Calendar.GetNextClubId() -> clubId: ClubId?
```

#### C_Calendar.GetNumDayEvents
```lua
C_Calendar.GetNumDayEvents(offsetMonths: number, monthDay: luaIndex) -> numDayEvents: number
```
Flags: secret args only when untainted

#### C_Calendar.GetNumGuildEvents
```lua
C_Calendar.GetNumGuildEvents() -> numGuildEvents: number
```

#### C_Calendar.GetNumInvites
```lua
C_Calendar.GetNumInvites() -> num: number
```

#### C_Calendar.GetNumPendingInvites
```lua
C_Calendar.GetNumPendingInvites() -> num: number
```

#### C_Calendar.GetRaidInfo
```lua
C_Calendar.GetRaidInfo(offsetMonths: number, monthDay: luaIndex, eventIndex: luaIndex) -> info: CalendarRaidInfo
```
Flags: secret args only when untainted

#### C_Calendar.IsActionPending
```lua
C_Calendar.IsActionPending() -> actionPending: bool
```

#### C_Calendar.IsEventOpen
```lua
C_Calendar.IsEventOpen() -> isOpen: bool
```

#### C_Calendar.MassInviteCommunity
```lua
C_Calendar.MassInviteCommunity(clubId: ClubId, minLevel: number, maxLevel: number, maxRankOrder: luaIndex?)
```
Flags: secret args only when untainted

#### C_Calendar.MassInviteGuild
```lua
C_Calendar.MassInviteGuild(minLevel: number, maxLevel: number, maxRankOrder: luaIndex)
```
Flags: secret args only when untainted

#### C_Calendar.OpenCalendar
```lua
C_Calendar.OpenCalendar()
```

#### C_Calendar.OpenEvent
```lua
C_Calendar.OpenEvent(offsetMonths: number, monthDay: luaIndex, index: luaIndex) -> success: bool
```
Flags: secret args only when untainted

#### C_Calendar.RemoveEvent
```lua
C_Calendar.RemoveEvent()
```

#### C_Calendar.SetAbsMonth
```lua
C_Calendar.SetAbsMonth(month: luaIndex, year: number)
```
Flags: secret args only when untainted

#### C_Calendar.SetMonth
```lua
C_Calendar.SetMonth(offsetMonths: number)
```
Flags: secret args only when untainted

#### C_Calendar.SetNextClubId
```lua
C_Calendar.SetNextClubId(clubId: ClubId?)
```
Flags: secret args only when untainted

#### C_Calendar.UpdateEvent
```lua
C_Calendar.UpdateEvent()
```
Flags: restricted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `CALENDAR_ACTION_PENDING` | pending | ✅ | ✅ |  |
| `CALENDAR_CLOSE_EVENT` |  | ✅ | ✅ |  |
| `CALENDAR_EVENT_ALARM` | title, hour, minute | ✅ | ✅ |  |
| `CALENDAR_NEW_EVENT` | isCopy | ✅ | ✅ |  |
| `CALENDAR_OPEN_EVENT` | calendarType | ✅ | ✅ |  |
| `CALENDAR_UPDATE_ERROR` | errorReason | ✅ | ✅ |  |
| `CALENDAR_UPDATE_ERROR_WITH_COUNT` | errorReason, count | ✅ | ✅ |  |
| `CALENDAR_UPDATE_ERROR_WITH_PLAYER_NAME` | errorReason, playerName | ✅ | ✅ |  |
| `CALENDAR_UPDATE_EVENT` |  | ✅ | ✅ |  |
| `CALENDAR_UPDATE_EVENT_LIST` |  | ✅ | ✅ | unique |
| `CALENDAR_UPDATE_GUILD_EVENTS` |  | ✅ | ✅ |  |
| `CALENDAR_UPDATE_INVITE_LIST` | hasCompleteList | ✅ | ✅ |  |
| `CALENDAR_UPDATE_PENDING_INVITES` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### CalendarDayEvent (Structure)
| Field | Type | Notes |
|---|---|---|
| `eventID` | CalendarEventID |  |
| `title` | string |  |
| `isCustomTitle` | bool |  |
| `startTime` | CalendarTime |  |
| `endTime` | CalendarTime |  |
| `calendarType` | cstring |  |
| `sequenceType` | cstring |  |
| `eventType` | CalendarEventType |  |
| `iconTexture` | fileID? |  |
| `modStatus` | cstring |  |
| `inviteStatus` | CalendarStatus |  |
| `invitedBy` | string |  |
| `difficulty` | number |  |
| `inviteType` | CalendarInviteType |  |
| `sequenceIndex` | luaIndex |  |
| `numSequenceDays` | number |  |
| `difficultyName` | cstring |  |
| `dontDisplayBanner` | bool |  |
| `dontDisplayEnd` | bool |  |
| `clubID` | ClubId |  |
| `isLocked` | bool |  |

### CalendarEventIndexInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `offsetMonths` | number |  |
| `monthDay` | luaIndex |  |
| `eventIndex` | luaIndex |  |

### CalendarEventInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `title` | string |  |
| `description` | string |  |
| `creator` | string? |  |
| `eventType` | CalendarEventType |  |
| `repeatOption` | CalendarEventRepeatOptions |  |
| `maxSize` | number |  |
| `textureIndex` | luaIndex? |  |
| `time` | CalendarTime |  |
| `lockoutTime` | CalendarTime |  |
| `isLocked` | bool |  |
| `isAutoApprove` | bool |  |
| `hasPendingInvite` | bool |  |
| `inviteStatus` | CalendarStatus? |  |
| `inviteType` | CalendarInviteType? |  |
| `calendarType` | string |  |
| `communityName` | string? |  |

### CalendarEventInviteInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string? |  |
| `level` | number |  |
| `className` | string? |  |
| `classFilename` | string? |  |
| `inviteStatus` | CalendarStatus? |  |
| `modStatus` | string? |  |
| `inviteIsMine` | bool |  |
| `type` | CalendarInviteType |  |
| `notes` | string |  |
| `classID` | number? |  |
| `guid` | WOWGUID |  |

### CalendarEventStatusOption (Structure)
| Field | Type | Notes |
|---|---|---|
| `status` | CalendarStatus |  |
| `statusString` | string |  |

### CalendarEventTextureInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `title` | string |  |
| `iconTexture` | fileID |  |
| `expansionLevel` | number |  |
| `difficultyId` | number? |  |
| `mapId` | number? |  |
| `isLfr` | bool? |  |

### CalendarEventTypeDisplayInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `displayString` | string |  |
| `eventType` | CalendarEventType |  |

### CalendarGuildEventInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `eventID` | CalendarEventID |  |
| `year` | number |  |
| `month` | luaIndex |  |
| `monthDay` | luaIndex |  |
| `weekday` | luaIndex |  |
| `hour` | number |  |
| `minute` | number |  |
| `eventType` | CalendarEventType |  |
| `title` | string |  |
| `calendarType` | string |  |
| `texture` | fileID |  |
| `inviteStatus` | CalendarStatus |  |
| `clubID` | ClubId |  |

### CalendarGuildFilterInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `minLevel` | number |  |
| `maxLevel` | number |  |
| `rank` | number |  |

### CalendarHolidayInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | cstring |  |
| `description` | cstring |  |
| `texture` | fileID |  |
| `startTime` | CalendarTime? |  |
| `endTime` | CalendarTime? |  |

### CalendarMonthInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `month` | luaIndex |  |
| `year` | number |  |
| `numDays` | number |  |
| `firstWeekday` | luaIndex |  |

### CalendarRaidInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `calendarType` | string |  |
| `raidID` | number |  |
| `time` | CalendarTime |  |
| `difficulty` | number |  |
| `difficultyName` | string? |  |

