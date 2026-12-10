# BehavioralMessaging (`C_BehavioralMessaging`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_BehavioralMessaging.SendNotificationReceipt(dbId, openTimeSeconds, readTimeSeconds)` |  |  |

### Signatures

#### C_BehavioralMessaging.SendNotificationReceipt
```lua
C_BehavioralMessaging.SendNotificationReceipt(dbId: NotificationDbId, openTimeSeconds: number, readTimeSeconds: number)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Notes |
|---|---|---|
| `BEHAVIORAL_NOTIFICATION` | notificationType, dbId |  |

