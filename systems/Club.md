# Club (`C_Club`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Club.AcceptInvitation(clubId)` |  | ✅ | ✅ | restricted |
| `C_Club.AddClubStreamChatChannel(clubId, streamId)` |  | ✅ | ✅ |  |
| `C_Club.AdvanceStreamViewMarker(clubId, streamId)` |  | ✅ | ✅ |  |
| `C_Club.AreMembersReady(clubId)` | membersReady | ✅ | ✅ |  |
| `C_Club.AssignMemberRole(clubId, memberId, roleId)` |  | ✅ | ✅ | restricted |
| `C_Club.CanResolvePlayerLocationFromClubMessageData(clubId, streamId, epoch, position)` | canResolve | ✅ | ✅ |  |
| `C_Club.ClearAutoAdvanceStreamViewMarker()` |  | ✅ | ✅ |  |
| `C_Club.ClearClubPresenceSubscription()` |  | ✅ | ✅ |  |
| `C_Club.CompareBattleNetDisplayName(clubId, lhsMemberId, rhsMemberId)` | comparison | ✅ | ✅ |  |
| `C_Club.CreateClub(name, [shortName], description, clubType, avatarId, [isCrossFaction])` |  | ✅ | ✅ | restricted |
| `C_Club.CreateStream(clubId, name, subject, leadersAndModeratorsOnly)` |  | ✅ | ✅ | restricted |
| `C_Club.CreateTicket(clubId, [allowedRedeemCount], [duration], [defaultStreamId], [isCrossFaction])` |  | ✅ | ✅ | restricted |
| `C_Club.DeclineInvitation(clubId)` |  | ✅ | ✅ | restricted |
| `C_Club.DestroyClub(clubId)` |  | ✅ | ✅ | restricted |
| `C_Club.DestroyMessage(clubId, streamId, messageId)` |  | ✅ | ✅ | restricted |
| `C_Club.DestroyStream(clubId, streamId)` |  | ✅ | ✅ | restricted |
| `C_Club.DestroyTicket(clubId, ticketId)` |  | ✅ | ✅ | restricted |
| `C_Club.DoesAnyCommunityHaveUnreadMessages()` | hasUnreadMessages | ✅ | ✅ |  |
| `C_Club.DoesCommunityHaveMembersOfTheOppositeFaction(clubId)` | hasMembersOfOppositeFaction | ✅ | ✅ |  |
| `C_Club.EditClub(clubId, [name], [shortName], [description], [avatarId], [broadcast], [crossFaction])` |  | ✅ | ✅ | restricted |
| `C_Club.EditMessage(clubId, streamId, messageId, message)` |  | ✅ | ✅ | restricted |
| `C_Club.EditStream(clubId, streamId, [name], [subject], [leadersAndModeratorsOnly])` |  | ✅ | ✅ | restricted |
| `C_Club.Flush()` |  | ✅ | ✅ |  |
| `C_Club.FocusCommunityStreams()` |  | ✅ | ✅ |  |
| `C_Club.FocusMembers(clubId)` |  | ✅ | ✅ |  |
| `C_Club.FocusStream(clubId, streamId)` | focused | ✅ | ✅ |  |
| `C_Club.GetAssignableRoles(clubId, memberId)` | assignableRoles | ✅ | ✅ |  |
| `C_Club.GetAvatarIdList(clubType)` | avatarIds | ✅ | ✅ |  |
| `C_Club.GetClubCapacity()` | capacity | ✅ | ✅ |  |
| `C_Club.GetClubInfo(clubId)` | info | ✅ | ✅ | secret in chat lockdown |
| `C_Club.GetClubLimits(clubType)` | clubLimits | ✅ | ✅ |  |
| `C_Club.GetClubMembers(clubId, [streamId])` | members | ✅ | ✅ | secret in chat lockdown |
| `C_Club.GetClubPrivileges(clubId)` | privilegeInfo | ✅ | ✅ |  |
| `C_Club.GetClubStreamNotificationSettings(clubId)` | settings | ✅ | ✅ |  |
| `C_Club.GetCommunityNameResultText(result)` | errorCode | ✅ | ✅ |  |
| `C_Club.GetGuildClubId()` | guildClubId | ✅ | ✅ |  |
| `C_Club.GetInfoFromLastCommunityChatLine()` | messageInfo, clubId, streamId, clubType | ✅ | ✅ | secret in chat lockdown |
| `C_Club.GetInvitationCandidates([filter], [maxResults], [cursorPosition], [allowFullMatch], clubId)` | candidates | ✅ | ✅ |  |
| `C_Club.GetInvitationInfo(clubId)` | invitation | ✅ | ✅ |  |
| `C_Club.GetInvitationsForClub(clubId)` | invitations | ✅ | ✅ |  |
| `C_Club.GetInvitationsForSelf()` | invitations | ✅ | ✅ |  |
| `C_Club.GetLastTicketResponse(ticket)` | error, info, showError | ✅ | ✅ | restricted |
| `C_Club.GetMemberInfo(clubId, memberId)` | info | ✅ | ✅ | secret in chat lockdown |
| `C_Club.GetMemberInfoForSelf(clubId)` | info | ✅ | ✅ |  |
| `C_Club.GetMessageInfo(clubId, streamId, messageId)` | message | ✅ | ✅ | secret in chat lockdown |
| `C_Club.GetMessageRanges(clubId, streamId)` | ranges | ✅ | ✅ | secret in chat lockdown |
| `C_Club.GetMessagesBefore(clubId, streamId, newest, count)` | messages | ✅ | ✅ | secret in chat lockdown |
| `C_Club.GetMessagesInRange(clubId, streamId, oldest, newest)` | messages | ✅ | ✅ | secret in chat lockdown |
| `C_Club.GetStreamInfo(clubId, streamId)` | streamInfo | ✅ | ✅ | secret in chat lockdown |
| `C_Club.GetStreamViewMarker(clubId, streamId)` | lastReadTime | ✅ | ✅ |  |
| `C_Club.GetStreams(clubId)` | streams | ✅ | ✅ | secret in chat lockdown |
| `C_Club.GetSubscribedClubs()` | clubs | ✅ | ✅ | secret in chat lockdown |
| `C_Club.GetTickets(clubId)` | tickets | ✅ | ✅ |  |
| `C_Club.IsAccountMuted(clubId)` | accountMuted | ✅ | ✅ |  |
| `C_Club.IsBeginningOfStream(clubId, streamId, messageId)` | isBeginningOfStream | ✅ | ✅ | secret in chat lockdown |
| `C_Club.IsEnabled()` | clubsEnabled | ✅ | ✅ |  |
| `C_Club.IsRestricted()` | restrictionReason | ✅ | ✅ |  |
| `C_Club.IsSubscribedToStream(clubId, streamId)` | subscribed | ✅ | ✅ |  |
| `C_Club.KickMember(clubId, memberId)` |  | ✅ | ✅ | restricted |
| `C_Club.LeaveClub(clubId)` |  | ✅ | ✅ | restricted |
| `C_Club.RedeemTicket(ticketId)` |  | ✅ | ✅ | restricted |
| `C_Club.RequestInvitationsForClub(clubId)` |  | ✅ | ✅ |  |
| `C_Club.RequestMoreMessagesBefore(clubId, streamId, [messageId], [count])` | alreadyHasMessages | ✅ | ✅ | secret in chat lockdown |
| `C_Club.RequestTicket(ticketId)` |  | ✅ | ✅ |  |
| `C_Club.RequestTickets(clubId)` |  | ✅ | ✅ |  |
| `C_Club.RevokeInvitation(clubId, memberId)` |  | ✅ | ✅ | restricted |
| `C_Club.SendBattleTagFriendRequest(guildClubId, memberId)` |  | ✅ | ✅ |  |
| `C_Club.SendCharacterInvitation(clubId, character)` |  | ✅ | ✅ | restricted |
| `C_Club.SendInvitation(clubId, memberId)` |  | ✅ | ✅ | restricted |
| `C_Club.SendMessage(clubId, streamId, message)` |  | ✅ | ✅ | restricted |
| `C_Club.SendTitleFriendRequest(guildClubId, memberId)` |  | ✅ | ✅ | restricted |
| `C_Club.SetAutoAdvanceStreamViewMarker(clubId, streamId)` |  | ✅ | ✅ |  |
| `C_Club.SetAvatarTexture(texture, avatarId, clubType)` |  | ✅ | ✅ | restricted |
| `C_Club.SetClubMemberNote(clubId, memberId, note)` |  | ✅ | ✅ | restricted |
| `C_Club.SetClubPresenceSubscription(clubId)` |  | ✅ | ✅ |  |
| `C_Club.SetClubStreamNotificationSettings(clubId, settings)` |  | ✅ | ✅ |  |
| `C_Club.SetCommunityID(communityID)` |  | ✅ | ✅ |  |
| `C_Club.SetFavorite(clubId, isFavorite)` |  | ✅ | ✅ |  |
| `C_Club.SetSocialQueueingEnabled(clubId, enabled)` |  | ✅ | ✅ |  |
| `C_Club.ShouldAllowClubType(clubType)` | clubTypeIsAllowed | ✅ | ✅ |  |
| `C_Club.UnfocusAllStreams(unsubscribe)` |  | ✅ | ✅ |  |
| `C_Club.UnfocusMembers(clubId)` |  | ✅ | ✅ |  |
| `C_Club.UnfocusStream(clubId, streamId)` |  | ✅ | ✅ |  |
| `C_Club.ValidateText(clubType, text, clubFieldType)` | result | ✅ | ✅ |  |

### Signatures

#### C_Club.AcceptInvitation
```lua
C_Club.AcceptInvitation(clubId: ClubId)
```
Flags: restricted, secret args only when untainted

#### C_Club.AddClubStreamChatChannel
```lua
C_Club.AddClubStreamChatChannel(clubId: ClubId, streamId: ClubStreamId)
```
Flags: secret args only when untainted

#### C_Club.AdvanceStreamViewMarker
```lua
C_Club.AdvanceStreamViewMarker(clubId: ClubId, streamId: ClubStreamId)
```
Flags: secret args only when untainted

#### C_Club.AreMembersReady
```lua
C_Club.AreMembersReady(clubId: ClubId) -> membersReady: bool
```
Flags: secret args only when untainted

#### C_Club.AssignMemberRole
```lua
C_Club.AssignMemberRole(clubId: ClubId, memberId: ClubMemberOpaqueId, roleId: ClubRoleIdentifier)
```
Flags: restricted, secret args only when untainted

#### C_Club.CanResolvePlayerLocationFromClubMessageData
```lua
C_Club.CanResolvePlayerLocationFromClubMessageData(clubId: ClubId, streamId: ClubStreamId, epoch: BigUInteger, position: BigUInteger) -> canResolve: bool
```
Flags: secret args only when untainted

#### C_Club.ClearAutoAdvanceStreamViewMarker
```lua
C_Club.ClearAutoAdvanceStreamViewMarker()
```

#### C_Club.ClearClubPresenceSubscription
```lua
C_Club.ClearClubPresenceSubscription()
```

#### C_Club.CompareBattleNetDisplayName
```lua
C_Club.CompareBattleNetDisplayName(clubId: ClubId, lhsMemberId: number, rhsMemberId: number) -> comparison: number
```
Flags: secret args only when untainted

#### C_Club.CreateClub
```lua
C_Club.CreateClub(name: string, shortName: string?, description: string, clubType: ClubType, avatarId: number, isCrossFaction: bool?)
```
Flags: restricted, secret args only when untainted

#### C_Club.CreateStream
> Check the canCreateStream privilege.
```lua
C_Club.CreateStream(clubId: ClubId, name: string, subject: string, leadersAndModeratorsOnly: bool)
```
Flags: restricted, secret args only when untainted

#### C_Club.CreateTicket
> Check canCreateTicket privilege.
```lua
C_Club.CreateTicket(clubId: ClubId, allowedRedeemCount: number?, duration: number?, defaultStreamId: ClubStreamId?, isCrossFaction: bool?)
```
Flags: restricted, secret args only when untainted

#### C_Club.DeclineInvitation
```lua
C_Club.DeclineInvitation(clubId: ClubId)
```
Flags: restricted, secret args only when untainted

#### C_Club.DestroyClub
> Check the canDestroy privilege.
```lua
C_Club.DestroyClub(clubId: ClubId)
```
Flags: restricted, secret args only when untainted

#### C_Club.DestroyMessage
```lua
C_Club.DestroyMessage(clubId: ClubId, streamId: ClubStreamId, messageId: ClubMessageIdentifier)
```
Flags: restricted, secret args only when untainted

#### C_Club.DestroyStream
> Check canDestroyStream privilege.
```lua
C_Club.DestroyStream(clubId: ClubId, streamId: ClubStreamId)
```
Flags: restricted, secret args only when untainted

#### C_Club.DestroyTicket
> Check canDestroyTicket privilege.
```lua
C_Club.DestroyTicket(clubId: ClubId, ticketId: string)
```
Flags: restricted, secret args only when untainted

#### C_Club.DoesAnyCommunityHaveUnreadMessages
```lua
C_Club.DoesAnyCommunityHaveUnreadMessages() -> hasUnreadMessages: bool
```

#### C_Club.DoesCommunityHaveMembersOfTheOppositeFaction
```lua
C_Club.DoesCommunityHaveMembersOfTheOppositeFaction(clubId: ClubId) -> hasMembersOfOppositeFaction: bool
```
Flags: secret args only when untainted

#### C_Club.EditClub
> nil arguments will not change existing club data
```lua
C_Club.EditClub(clubId: ClubId, name: string?, shortName: string?, description: string?, avatarId: number?, broadcast: string?, crossFaction: bool?)
```
Flags: restricted, secret args only when untainted

#### C_Club.EditMessage
```lua
C_Club.EditMessage(clubId: ClubId, streamId: ClubStreamId, messageId: ClubMessageIdentifier, message: string)
```
Flags: restricted, secret args only when untainted

#### C_Club.EditStream
> Check the canSetStreamName, canSetStreamSubject, canSetStreamAccess privileges. nil arguments will not change existing stream data.
```lua
C_Club.EditStream(clubId: ClubId, streamId: ClubStreamId, name: string?, subject: string?, leadersAndModeratorsOnly: bool?)
```
Flags: restricted, secret args only when untainted

#### C_Club.Flush
```lua
C_Club.Flush()
```

#### C_Club.FocusCommunityStreams
```lua
C_Club.FocusCommunityStreams()
```

#### C_Club.FocusMembers
```lua
C_Club.FocusMembers(clubId: ClubId)
```
Flags: secret args only when untainted

#### C_Club.FocusStream
```lua
C_Club.FocusStream(clubId: ClubId, streamId: ClubStreamId) -> focused: bool
```
Flags: secret args only when untainted

#### C_Club.GetAssignableRoles
```lua
C_Club.GetAssignableRoles(clubId: ClubId, memberId: ClubMemberOpaqueId) -> assignableRoles: ClubRoleIdentifier[]
```
Flags: secret args only when untainted

#### C_Club.GetAvatarIdList
> listen for AVATAR_LIST_UPDATED event. This can happen if we haven't downloaded the battle.net avatar list yet
```lua
C_Club.GetAvatarIdList(clubType: ClubType) -> avatarIds: number[]?
```
Flags: secret args only when untainted

#### C_Club.GetClubCapacity
```lua
C_Club.GetClubCapacity() -> capacity: number
```

#### C_Club.GetClubInfo
```lua
C_Club.GetClubInfo(clubId: ClubId) -> info: ClubInfo?
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_Club.GetClubLimits
```lua
C_Club.GetClubLimits(clubType: ClubType) -> clubLimits: ClubLimits
```
Flags: secret args only when untainted

#### C_Club.GetClubMembers
```lua
C_Club.GetClubMembers(clubId: ClubId, streamId: ClubStreamId?) -> members: ClubMemberOpaqueId[]
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_Club.GetClubPrivileges
> The privileges for the logged in user for this club
```lua
C_Club.GetClubPrivileges(clubId: ClubId) -> privilegeInfo: ClubPrivilegeInfo
```
Flags: secret args only when untainted

#### C_Club.GetClubStreamNotificationSettings
```lua
C_Club.GetClubStreamNotificationSettings(clubId: ClubId) -> settings: ClubStreamNotificationSetting[]
```
Flags: secret args only when untainted

#### C_Club.GetCommunityNameResultText
```lua
C_Club.GetCommunityNameResultText(result: ValidateNameResult) -> errorCode: cstring?
```
Flags: secret args only when untainted

#### C_Club.GetGuildClubId
```lua
C_Club.GetGuildClubId() -> guildClubId: ClubId?
```

#### C_Club.GetInfoFromLastCommunityChatLine
```lua
C_Club.GetInfoFromLastCommunityChatLine() -> messageInfo: ClubMessageInfo, clubId: ClubId, streamId: ClubStreamId, clubType: ClubType
```
Flags: secret in chat lockdown

#### C_Club.GetInvitationCandidates
> Returns a list of players that you can send a request to a Battle.net club. Returns an empty list for Character based clubs
```lua
C_Club.GetInvitationCandidates(filter: string?, maxResults: number?, cursorPosition: number?, allowFullMatch: bool?, clubId: ClubId) -> candidates: ClubInvitationCandidateInfo[]
```
Flags: secret args only when untainted

#### C_Club.GetInvitationInfo
> Get info about a specific club the active player has been invited to.
```lua
C_Club.GetInvitationInfo(clubId: ClubId) -> invitation: ClubSelfInvitationInfo?
```
Flags: secret args only when untainted

#### C_Club.GetInvitationsForClub
> Get the pending invitations for this club. Call RequestInvitationsForClub() to retrieve invitations from server.
```lua
C_Club.GetInvitationsForClub(clubId: ClubId) -> invitations: ClubInvitationInfo[]
```
Flags: secret args only when untainted

#### C_Club.GetInvitationsForSelf
> These are the clubs the active player has been invited to.
```lua
C_Club.GetInvitationsForSelf() -> invitations: ClubSelfInvitationInfo[]
```

#### C_Club.GetLastTicketResponse
```lua
C_Club.GetLastTicketResponse(ticket: string) -> error: ClubErrorType, info: ClubInfo?, showError: bool
```
Flags: restricted, secret args only when untainted

#### C_Club.GetMemberInfo
```lua
C_Club.GetMemberInfo(clubId: ClubId, memberId: ClubMemberOpaqueId) -> info: ClubMemberInfo?
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_Club.GetMemberInfoForSelf
> Info for the logged in user for this club
```lua
C_Club.GetMemberInfoForSelf(clubId: ClubId) -> info: ClubMemberInfo?
```
Flags: secret args only when untainted

#### C_Club.GetMessageInfo
> Get info about a particular message.
```lua
C_Club.GetMessageInfo(clubId: ClubId, streamId: ClubStreamId, messageId: ClubMessageIdentifier) -> message: ClubMessageInfo?
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_Club.GetMessageRanges
> Get the ranges of the messages currently downloaded.
```lua
C_Club.GetMessageRanges(clubId: ClubId, streamId: ClubStreamId) -> ranges: ClubMessageRange[]
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_Club.GetMessagesBefore
> Get downloaded messages before (and including) the specified messageId limited by count. These are filtered by ignored players
```lua
C_Club.GetMessagesBefore(clubId: ClubId, streamId: ClubStreamId, newest: ClubMessageIdentifier, count: number) -> messages: ClubMessageInfo[]
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_Club.GetMessagesInRange
> Get downloaded messages in the given range. These are filtered by ignored players
```lua
C_Club.GetMessagesInRange(clubId: ClubId, streamId: ClubStreamId, oldest: ClubMessageIdentifier, newest: ClubMessageIdentifier) -> messages: ClubMessageInfo[]
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_Club.GetStreamInfo
```lua
C_Club.GetStreamInfo(clubId: ClubId, streamId: ClubStreamId) -> streamInfo: ClubStreamInfo?
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_Club.GetStreamViewMarker
```lua
C_Club.GetStreamViewMarker(clubId: ClubId, streamId: ClubStreamId) -> lastReadTime: BigUInteger?
```
Flags: secret args only when untainted

#### C_Club.GetStreams
```lua
C_Club.GetStreams(clubId: ClubId) -> streams: ClubStreamInfo[]
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_Club.GetSubscribedClubs
```lua
C_Club.GetSubscribedClubs() -> clubs: ClubInfo[]
```
Flags: secret in chat lockdown

#### C_Club.GetTickets
> Get the existing tickets for this club. Call RequestTickets() to retrieve tickets from server.
```lua
C_Club.GetTickets(clubId: ClubId) -> tickets: ClubTicketInfo[]
```
Flags: secret args only when untainted

#### C_Club.IsAccountMuted
```lua
C_Club.IsAccountMuted(clubId: ClubId) -> accountMuted: bool
```
Flags: secret args only when untainted

#### C_Club.IsBeginningOfStream
> Returns whether the given message is the first message in the stream, taking into account ignored messages
```lua
C_Club.IsBeginningOfStream(clubId: ClubId, streamId: ClubStreamId, messageId: ClubMessageIdentifier) -> isBeginningOfStream: bool
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_Club.IsEnabled
```lua
C_Club.IsEnabled() -> clubsEnabled: bool
```

#### C_Club.IsRestricted
```lua
C_Club.IsRestricted() -> restrictionReason: ClubRestrictionReason
```

#### C_Club.IsSubscribedToStream
```lua
C_Club.IsSubscribedToStream(clubId: ClubId, streamId: ClubStreamId) -> subscribed: bool
```
Flags: secret args only when untainted

#### C_Club.KickMember
> Check kickableRoleIds privilege.
```lua
C_Club.KickMember(clubId: ClubId, memberId: ClubMemberOpaqueId)
```
Flags: restricted, secret args only when untainted

#### C_Club.LeaveClub
```lua
C_Club.LeaveClub(clubId: ClubId)
```
Flags: restricted, secret args only when untainted

#### C_Club.RedeemTicket
```lua
C_Club.RedeemTicket(ticketId: string)
```
Flags: restricted, secret args only when untainted

#### C_Club.RequestInvitationsForClub
> Request invitations for this club from server. Check canGetInvitation privilege.
```lua
C_Club.RequestInvitationsForClub(clubId: ClubId)
```
Flags: secret args only when untainted

#### C_Club.RequestMoreMessagesBefore
> Call this when the user scrolls near the top of the message view, and more need to be displayed. The history will be downloaded backwards (newest to oldest).
```lua
C_Club.RequestMoreMessagesBefore(clubId: ClubId, streamId: ClubStreamId, messageId: ClubMessageIdentifier?, count: number?) -> alreadyHasMessages: bool
```
Flags: secret in chat lockdown, secret args only when untainted

#### C_Club.RequestTicket
```lua
C_Club.RequestTicket(ticketId: string)
```
Flags: secret args only when untainted

#### C_Club.RequestTickets
> Request tickets from server. Check canGetTicket privilege.
```lua
C_Club.RequestTickets(clubId: ClubId)
```
Flags: secret args only when untainted

#### C_Club.RevokeInvitation
> Check canRevokeOwnInvitation or canRevokeOtherInvitation
```lua
C_Club.RevokeInvitation(clubId: ClubId, memberId: ClubMemberOpaqueId)
```
Flags: restricted, secret args only when untainted

#### C_Club.SendBattleTagFriendRequest
```lua
C_Club.SendBattleTagFriendRequest(guildClubId: ClubId, memberId: ClubMemberOpaqueId)
```
Flags: secret args only when untainted

#### C_Club.SendCharacterInvitation
```lua
C_Club.SendCharacterInvitation(clubId: ClubId, character: string)
```
Flags: restricted, secret args only when untainted

#### C_Club.SendInvitation
> Check the canSendInvitation privilege.
```lua
C_Club.SendInvitation(clubId: ClubId, memberId: ClubMemberOpaqueId)
```
Flags: restricted, secret args only when untainted

#### C_Club.SendMessage
```lua
C_Club.SendMessage(clubId: ClubId, streamId: ClubStreamId, message: string)
```
Flags: restricted, secret args only when untainted

#### C_Club.SendTitleFriendRequest
```lua
C_Club.SendTitleFriendRequest(guildClubId: ClubId, memberId: ClubMemberOpaqueId)
```
Flags: restricted, secret args only when untainted

#### C_Club.SetAutoAdvanceStreamViewMarker
> Only one stream can be set for auto-advance at a time. Focused streams will have their view times advanced automatically.
```lua
C_Club.SetAutoAdvanceStreamViewMarker(clubId: ClubId, streamId: ClubStreamId)
```
Flags: secret args only when untainted

#### C_Club.SetAvatarTexture
```lua
C_Club.SetAvatarTexture(texture: SimpleTexture, avatarId: number, clubType: ClubType)
```
Flags: restricted, secret args only when untainted

#### C_Club.SetClubMemberNote
> Check the canSetOwnMemberNote and canSetOtherMemberNote privileges.
```lua
C_Club.SetClubMemberNote(clubId: ClubId, memberId: ClubMemberOpaqueId, note: string)
```
Flags: restricted, secret args only when untainted

#### C_Club.SetClubPresenceSubscription
> You can only be subscribed to 0 or 1 clubs for presence.  Subscribing to a new club automatically unsuscribes you to existing subscription.
```lua
C_Club.SetClubPresenceSubscription(clubId: ClubId)
```
Flags: secret args only when untainted

#### C_Club.SetClubStreamNotificationSettings
```lua
C_Club.SetClubStreamNotificationSettings(clubId: ClubId, settings: ClubStreamNotificationSetting[])
```
Flags: secret args only when untainted

#### C_Club.SetCommunityID
```lua
C_Club.SetCommunityID(communityID: BigUInteger)
```
Flags: secret args only when untainted

#### C_Club.SetFavorite
```lua
C_Club.SetFavorite(clubId: ClubId, isFavorite: bool)
```
Flags: secret args only when untainted

#### C_Club.SetSocialQueueingEnabled
```lua
C_Club.SetSocialQueueingEnabled(clubId: ClubId, enabled: bool)
```
Flags: secret args only when untainted

#### C_Club.ShouldAllowClubType
```lua
C_Club.ShouldAllowClubType(clubType: ClubType) -> clubTypeIsAllowed: bool
```
Flags: secret args only when untainted

#### C_Club.UnfocusAllStreams
```lua
C_Club.UnfocusAllStreams(unsubscribe: bool)
```
Flags: secret args only when untainted

#### C_Club.UnfocusMembers
```lua
C_Club.UnfocusMembers(clubId: ClubId)
```
Flags: secret args only when untainted

#### C_Club.UnfocusStream
```lua
C_Club.UnfocusStream(clubId: ClubId, streamId: ClubStreamId)
```
Flags: secret args only when untainted

#### C_Club.ValidateText
```lua
C_Club.ValidateText(clubType: ClubType, text: string, clubFieldType: ClubFieldType) -> result: ValidateNameResult
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `AVATAR_LIST_UPDATED` | clubType | ✅ | ✅ |  |
| `CLUB_ADDED` | clubId | ✅ | ✅ |  |
| `CLUB_ERROR` | action, error, clubType | ✅ | ✅ |  |
| `CLUB_INVITATIONS_RECEIVED_FOR_CLUB` | clubId | ✅ | ✅ |  |
| `CLUB_INVITATION_ADDED_FOR_SELF` | invitation | ✅ | ✅ |  |
| `CLUB_INVITATION_REMOVED_FOR_SELF` | invitationId | ✅ | ✅ |  |
| `CLUB_MEMBERS_UPDATED` | clubId | ✅ | ✅ | unique |
| `CLUB_MEMBER_ADDED` | clubId, memberId | ✅ | ✅ |  |
| `CLUB_MEMBER_PRESENCE_UPDATED` | clubId, memberId, presence | ✅ | ✅ |  |
| `CLUB_MEMBER_REMOVED` | clubId, memberId | ✅ | ✅ |  |
| `CLUB_MEMBER_ROLE_UPDATED` | clubId, memberId, roleId | ✅ | ✅ |  |
| `CLUB_MEMBER_UPDATED` | clubId, memberId | ✅ | ✅ |  |
| `CLUB_MESSAGE_ADDED` | clubId, streamId, messageId | ✅ | ✅ |  |
| `CLUB_MESSAGE_HISTORY_RECEIVED` | clubId, streamId, downloadedRange, contiguousRange | ✅ | ✅ |  |
| `CLUB_MESSAGE_UPDATED` | clubId, streamId, messageId | ✅ | ✅ |  |
| `CLUB_REMOVED` | clubId | ✅ | ✅ |  |
| `CLUB_REMOVED_MESSAGE` | clubName, clubRemovedReason | ✅ | ✅ |  |
| `CLUB_SELF_MEMBER_ROLE_UPDATED` | clubId, roleId | ✅ | ✅ |  |
| `CLUB_STREAMS_LOADED` | clubId | ✅ | ✅ |  |
| `CLUB_STREAM_ADDED` | clubId, streamId | ✅ | ✅ | unique |
| `CLUB_STREAM_REMOVED` | clubId, streamId | ✅ | ✅ | unique |
| `CLUB_STREAM_SUBSCRIBED` | clubId, streamId | ✅ | ✅ |  |
| `CLUB_STREAM_UNSUBSCRIBED` | clubId, streamId | ✅ | ✅ |  |
| `CLUB_STREAM_UPDATED` | clubId, streamId | ✅ | ✅ | unique |
| `CLUB_TICKETS_RECEIVED` | clubId | ✅ | ✅ |  |
| `CLUB_TICKET_CREATED` | clubId, ticketInfo | ✅ | ✅ |  |
| `CLUB_TICKET_RECEIVED` | ticket | ✅ | ✅ |  |
| `CLUB_UPDATED` | clubId | ✅ | ✅ |  |
| `INITIAL_CLUBS_LOADED` |  | ✅ | ✅ |  |
| `STREAM_VIEW_MARKER_UPDATED` | clubId, streamId, lastReadTime | ✅ | ✅ | unique |

## Tables (enums and structures)

### ClubActionType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `ErrorClubActionSubscribe` | ClubActionType | = 0 |
| `ErrorClubActionCreate` | ClubActionType | = 1 |
| `ErrorClubActionEdit` | ClubActionType | = 2 |
| `ErrorClubActionDestroy` | ClubActionType | = 3 |
| `ErrorClubActionLeave` | ClubActionType | = 4 |
| `ErrorClubActionCreateTicket` | ClubActionType | = 5 |
| `ErrorClubActionDestroyTicket` | ClubActionType | = 6 |
| `ErrorClubActionRedeemTicket` | ClubActionType | = 7 |
| `ErrorClubActionGetTicket` | ClubActionType | = 8 |
| `ErrorClubActionGetTickets` | ClubActionType | = 9 |
| `ErrorClubActionGetBans` | ClubActionType | = 10 |
| `ErrorClubActionGetInvitations` | ClubActionType | = 11 |
| `ErrorClubActionRevokeInvitation` | ClubActionType | = 12 |
| `ErrorClubActionAcceptInvitation` | ClubActionType | = 13 |
| `ErrorClubActionDeclineInvitation` | ClubActionType | = 14 |
| `ErrorClubActionCreateStream` | ClubActionType | = 15 |
| `ErrorClubActionEditStream` | ClubActionType | = 16 |
| `ErrorClubActionDestroyStream` | ClubActionType | = 17 |
| `ErrorClubActionInviteMember` | ClubActionType | = 18 |
| `ErrorClubActionEditMember` | ClubActionType | = 19 |
| `ErrorClubActionEditMemberNote` | ClubActionType | = 20 |
| `ErrorClubActionKickMember` | ClubActionType | = 21 |
| `ErrorClubActionAddBan` | ClubActionType | = 22 |
| `ErrorClubActionRemoveBan` | ClubActionType | = 23 |
| `ErrorClubActionCreateMessage` | ClubActionType | = 24 |
| `ErrorClubActionEditMessage` | ClubActionType | = 25 |
| `ErrorClubActionDestroyMessage` | ClubActionType | = 26 |

### ClubErrorType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `ErrorCommunitiesNone` | ClubErrorType | = 0 |
| `ErrorCommunitiesUnknown` | ClubErrorType | = 1 |
| `ErrorCommunitiesNeutralFaction` | ClubErrorType | = 2 |
| `ErrorCommunitiesUnknownRealm` | ClubErrorType | = 3 |
| `ErrorCommunitiesBadTarget` | ClubErrorType | = 4 |
| `ErrorCommunitiesWrongFaction` | ClubErrorType | = 5 |
| `ErrorCommunitiesRestricted` | ClubErrorType | = 6 |
| `ErrorCommunitiesIgnored` | ClubErrorType | = 7 |
| `ErrorCommunitiesGuild` | ClubErrorType | = 8 |
| `ErrorCommunitiesWrongRegion` | ClubErrorType | = 9 |
| `ErrorCommunitiesUnknownTicket` | ClubErrorType | = 10 |
| `ErrorCommunitiesMissingShortName` | ClubErrorType | = 11 |
| `ErrorCommunitiesProfanity` | ClubErrorType | = 12 |
| `ErrorCommunitiesTrial` | ClubErrorType | = 13 |
| `ErrorCommunitiesVeteranTrial` | ClubErrorType | = 14 |
| `ErrorCommunitiesChatMute` | ClubErrorType | = 15 |
| `ErrorClubFull` | ClubErrorType | = 16 |
| `ErrorClubNoClub` | ClubErrorType | = 17 |
| `ErrorClubNotMember` | ClubErrorType | = 18 |
| `ErrorClubAlreadyMember` | ClubErrorType | = 19 |
| `ErrorClubNoSuchMember` | ClubErrorType | = 20 |
| `ErrorClubNoSuchInvitation` | ClubErrorType | = 21 |
| `ErrorClubInvitationAlreadyExists` | ClubErrorType | = 22 |
| `ErrorClubInvalidRoleID` | ClubErrorType | = 23 |
| `ErrorClubInsufficientPrivileges` | ClubErrorType | = 24 |
| `ErrorClubTooManyClubsJoined` | ClubErrorType | = 25 |
| `ErrorClubVoiceFull` | ClubErrorType | = 26 |
| `ErrorClubStreamNoStream` | ClubErrorType | = 27 |
| `ErrorClubStreamInvalidName` | ClubErrorType | = 28 |
| `ErrorClubStreamCountAtMin` | ClubErrorType | = 29 |
| `ErrorClubStreamCountAtMax` | ClubErrorType | = 30 |
| `ErrorClubMemberHasRequiredRole` | ClubErrorType | = 31 |
| `ErrorClubSentInvitationCountAtMax` | ClubErrorType | = 32 |
| `ErrorClubReceivedInvitationCountAtMax` | ClubErrorType | = 33 |
| `ErrorClubTargetIsBanned` | ClubErrorType | = 34 |
| `ErrorClubBanAlreadyExists` | ClubErrorType | = 35 |
| `ErrorClubBanCountAtMax` | ClubErrorType | = 36 |
| `ErrorClubTicketCountAtMax` | ClubErrorType | = 37 |
| `ErrorClubTicketNoSuchTicket` | ClubErrorType | = 38 |
| `ErrorClubTicketHasConsumedAllowedRedeemCount` | ClubErrorType | = 39 |
| `ErrorClubDoesntAllowCrossFaction` | ClubErrorType | = 40 |
| `ErrorClubEditHasCrossFactionMembers` | ClubErrorType | = 41 |

### ClubFieldType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `ClubName` | ClubFieldType | = 0 |
| `ClubShortName` | ClubFieldType | = 1 |
| `ClubDescription` | ClubFieldType | = 2 |
| `ClubBroadcast` | ClubFieldType | = 3 |
| `ClubStreamName` | ClubFieldType | = 4 |
| `ClubStreamSubject` | ClubFieldType | = 5 |
| `NumTypes` | ClubFieldType | = 6 |

### ClubInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `clubId` | ClubId |  |
| `name` | string |  |
| `shortName` | string? |  |
| `description` | string |  |
| `broadcast` | string |  |
| `clubType` | ClubType |  |
| `avatarId` | number |  |
| `memberCount` | number? |  |
| `favoriteTimeStamp` | BigUInteger? |  |
| `joinTime` | BigUInteger? |  |
| `socialQueueingEnabled` | bool? |  |
| `crossFaction` | bool? |  |

### ClubInvitationCandidateInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `memberId` | ClubMemberOpaqueId |  |
| `name` | string |  |
| `priority` | luaIndex |  |
| `status` | ClubInvitationCandidateStatus |  |

### ClubInvitationCandidateStatus (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Available` | ClubInvitationCandidateStatus | = 0 |
| `InvitePending` | ClubInvitationCandidateStatus | = 1 |
| `AlreadyMember` | ClubInvitationCandidateStatus | = 2 |

### ClubInvitationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `invitationId` | ClubInvitationId |  |
| `isMyInvitation` | bool |  |
| `invitee` | ClubMemberInfo |  |

### ClubLimits (Structure)
| Field | Type | Notes |
|---|---|---|
| `maximumNumberOfStreams` | number |  |

### ClubMemberInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `isSelf` | bool |  |
| `memberId` | ClubMemberOpaqueId |  |
| `name` | string? | name may be encoded as a Kstring |
| `role` | ClubRoleIdentifier? |  |
| `presence` | ClubMemberPresence |  |
| `clubType` | ClubType? |  |
| `guid` | WOWGUID? |  |
| `bnetAccountId` | number? |  |
| `memberNote` | string? |  |
| `officerNote` | string? |  |
| `classID` | number? |  |
| `race` | number? |  |
| `level` | number? |  |
| `zone` | string? |  |
| `achievementPoints` | number? |  |
| `profession1ID` | number? |  |
| `profession1Rank` | number? |  |
| `profession1Name` | string? |  |
| `profession2ID` | number? |  |
| `profession2Rank` | number? |  |
| `profession2Name` | string? |  |
| `lastOnlineYear` | number? |  |
| `lastOnlineMonth` | number? |  |
| `lastOnlineDay` | number? |  |
| `lastOnlineHour` | number? |  |
| `guildRank` | string? |  |
| `guildRankOrder` | luaIndex? |  |
| `isRemoteChat` | bool? |  |
| `overallDungeonScore` | number? |  |
| `faction` | PvPFaction? |  |
| `timerunningSeasonID` | number? |  |
| `discordInfo` | DiscordChatInfo? |  |

### ClubMemberPresence (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Unknown` | ClubMemberPresence | = 0 |
| `Online` | ClubMemberPresence | = 1 |
| `OnlineMobile` | ClubMemberPresence | = 2 |
| `Offline` | ClubMemberPresence | = 3 |
| `Away` | ClubMemberPresence | = 4 |
| `Busy` | ClubMemberPresence | = 5 |

### ClubMessageIdentifier (Structure)
| Field | Type | Notes |
|---|---|---|
| `epoch` | BigUInteger | number of microseconds since the UNIX epoch. |
| `position` | BigUInteger | sort order for messages at the same time |

### ClubMessageInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `messageId` | ClubMessageIdentifier |  |
| `content` | kstringClubMessage |  |
| `author` | ClubMemberInfo |  |
| `destroyer` | ClubMemberInfo? | May be nil even if the message has been destroyed |
| `destroyed` | bool |  |
| `edited` | bool |  |

### ClubMessageRange (Structure)
| Field | Type | Notes |
|---|---|---|
| `oldestMessageId` | ClubMessageIdentifier |  |
| `newestMessageId` | ClubMessageIdentifier |  |

### ClubPrivilegeInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `canDestroy` | bool |  |
| `canSetAttribute` | bool |  |
| `canSetName` | bool |  |
| `canSetDescription` | bool |  |
| `canSetAvatar` | bool |  |
| `canSetBroadcast` | bool |  |
| `canSetPrivacyLevel` | bool |  |
| `canSetOwnMemberAttribute` | bool |  |
| `canSetOtherMemberAttribute` | bool |  |
| `canSetOwnMemberNote` | bool |  |
| `canSetOtherMemberNote` | bool |  |
| `canSetOwnVoiceState` | bool |  |
| `canSetOwnPresenceLevel` | bool |  |
| `canUseVoice` | bool |  |
| `canVoiceMuteMemberForAll` | bool |  |
| `canGetInvitation` | bool |  |
| `canSendInvitation` | bool |  |
| `canSendGuestInvitation` | bool |  |
| `canRevokeOwnInvitation` | bool |  |
| `canRevokeOtherInvitation` | bool |  |
| `canGetBan` | bool |  |
| `canGetSuggestion` | bool |  |
| `canSuggestMember` | bool |  |
| `canGetTicket` | bool |  |
| `canCreateTicket` | bool |  |
| `canDestroyTicket` | bool |  |
| `canAddBan` | bool |  |
| `canRemoveBan` | bool |  |
| `canCreateStream` | bool |  |
| `canDestroyStream` | bool |  |
| `canSetStreamPosition` | bool |  |
| `canSetStreamAttribute` | bool |  |
| `canSetStreamName` | bool |  |
| `canSetStreamSubject` | bool |  |
| `canSetStreamAccess` | bool |  |
| `canSetStreamVoiceLevel` | bool |  |
| `canCreateMessage` | bool |  |
| `canDestroyOwnMessage` | bool |  |
| `canDestroyOtherMessage` | bool |  |
| `canEditOwnMessage` | bool |  |
| `canPinMessage` | bool |  |
| `kickableRoleIds` | number[] | Roles that can be kicked and banned |

### ClubRemovedReason (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | ClubRemovedReason | = 0 |
| `Banned` | ClubRemovedReason | = 1 |
| `Removed` | ClubRemovedReason | = 2 |
| `ClubDestroyed` | ClubRemovedReason | = 3 |

### ClubRestrictionReason (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | ClubRestrictionReason | = 0 |
| `Unavailable` | ClubRestrictionReason | = 1 |

### ClubRoleInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `roleId` | number |  |
| `name` | string |  |
| `required` | bool | At least one user must be in this role |
| `unique` | bool | At most one user can be in this role |

### ClubSelfInvitationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `invitationId` | ClubInvitationId |  |
| `club` | ClubInfo |  |
| `inviter` | ClubMemberInfo |  |
| `leaders` | ClubMemberInfo[] |  |

### ClubStreamInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `streamId` | ClubStreamId |  |
| `name` | string |  |
| `subject` | string |  |
| `leadersAndModeratorsOnly` | bool |  |
| `streamType` | ClubStreamType |  |
| `creationTime` | BigUInteger |  |

### ClubStreamNotificationFilter (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | ClubStreamNotificationFilter | = 0 |
| `Mention` | ClubStreamNotificationFilter | = 1 |
| `All` | ClubStreamNotificationFilter | = 2 |

### ClubStreamNotificationSetting (Structure)
| Field | Type | Notes |
|---|---|---|
| `streamId` | ClubStreamId |  |
| `filter` | ClubStreamNotificationFilter |  |

### ClubStreamType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `General` | ClubStreamType | = 0 |
| `Guild` | ClubStreamType | = 1 |
| `Officer` | ClubStreamType | = 2 |
| `Discord` | ClubStreamType | = 3 |
| `Other` | ClubStreamType | = 4 |

### ClubTicketInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `ticketId` | string |  |
| `allowedRedeemCount` | number |  |
| `currentRedeemCount` | number |  |
| `creationTime` | BigUInteger | Creation time in microseconds since the UNIX epoch. |
| `expirationTime` | BigUInteger | Expiration time in microseconds since the UNIX epoch. |
| `defaultStreamId` | ClubStreamId? |  |
| `creator` | ClubMemberInfo |  |

### ClubType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `BattleNet` | ClubType | = 0 |
| `Character` | ClubType | = 1 |
| `Guild` | ClubType | = 2 |
| `Other` | ClubType | = 3 |

