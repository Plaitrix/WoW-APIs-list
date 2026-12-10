# SocialRestrictions (`C_SocialRestrictions`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_SocialRestrictions.AcknowledgeAgeVerificationRestriction()` |  | ✅ | ✅ |  |
| `C_SocialRestrictions.AcknowledgeRegionalChatDisabled()` |  | ✅ | ✅ |  |
| `C_SocialRestrictions.CanReceiveChat()` | canReceiveChat | ✅ | ✅ |  |
| `C_SocialRestrictions.CanSendChat()` | canSendChat | ✅ | ✅ |  |
| `C_SocialRestrictions.IsAgeVerificationRestricted()` | restricted | ✅ | ✅ |  |
| `C_SocialRestrictions.IsAgeVerificationRestrictedMinor()` | isMinor | ✅ | ✅ | restricted |
| `C_SocialRestrictions.IsChatDisabled()` | disabled | ✅ | ✅ |  |
| `C_SocialRestrictions.IsFriendsDisabled()` | disabled | ✅ | ✅ |  |
| `C_SocialRestrictions.IsMuted()` | isMuted | ✅ | ✅ |  |
| `C_SocialRestrictions.IsSilenced()` | isSilenced | ✅ | ✅ |  |
| `C_SocialRestrictions.IsSquelched()` | isSquelched | ✅ | ✅ |  |
| `C_SocialRestrictions.SetChatDisabled(disabled)` |  | ✅ | ✅ |  |

### Signatures

#### C_SocialRestrictions.AcknowledgeAgeVerificationRestriction
```lua
C_SocialRestrictions.AcknowledgeAgeVerificationRestriction()
```

#### C_SocialRestrictions.AcknowledgeRegionalChatDisabled
```lua
C_SocialRestrictions.AcknowledgeRegionalChatDisabled()
```

#### C_SocialRestrictions.CanReceiveChat
> Returns true if the player meets all conditions that allow them to receive chat messages.
```lua
C_SocialRestrictions.CanReceiveChat() -> canReceiveChat: bool
```

#### C_SocialRestrictions.CanSendChat
> Returns true if the player meets all conditions that allow them to send chat messages.
```lua
C_SocialRestrictions.CanSendChat() -> canSendChat: bool
```

#### C_SocialRestrictions.IsAgeVerificationRestricted
> Returns true if the account is restricted by the Age Verification feature.
```lua
C_SocialRestrictions.IsAgeVerificationRestricted() -> restricted: bool
```

#### C_SocialRestrictions.IsAgeVerificationRestrictedMinor
> Returns true if the Age Verification restriction is because the account belongs to a minor, as opposed to an adult who has not yet verified their age.
```lua
C_SocialRestrictions.IsAgeVerificationRestrictedMinor() -> isMinor: bool
```
Flags: restricted

#### C_SocialRestrictions.IsChatDisabled
```lua
C_SocialRestrictions.IsChatDisabled() -> disabled: bool
```

#### C_SocialRestrictions.IsFriendsDisabled
```lua
C_SocialRestrictions.IsFriendsDisabled() -> disabled: bool
```

#### C_SocialRestrictions.IsMuted
```lua
C_SocialRestrictions.IsMuted() -> isMuted: bool
```

#### C_SocialRestrictions.IsSilenced
```lua
C_SocialRestrictions.IsSilenced() -> isSilenced: bool
```

#### C_SocialRestrictions.IsSquelched
```lua
C_SocialRestrictions.IsSquelched() -> isSquelched: bool
```

#### C_SocialRestrictions.SetChatDisabled
```lua
C_SocialRestrictions.SetChatDisabled(disabled: bool)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ALERT_AGE_VERIFICATION_RESTRICTED` |  | ✅ | ✅ |  |
| `ALERT_REGIONAL_CHAT_DISABLED` |  | ✅ | ✅ |  |
| `CHAT_DISABLED_CHANGED` | disabled | ✅ | ✅ |  |
| `CHAT_DISABLED_CHANGE_FAILED` | disabled | ✅ | ✅ |  |

