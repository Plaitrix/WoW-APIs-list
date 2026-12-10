# ExternalEventURL (`C_ExternalEventURL`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_ExternalEventURL.CanShow()` | canShow |  |
| `C_ExternalEventURL.HasURL()` | hasURL |  |
| `C_ExternalEventURL.IsNew()` | isNew |  |
| `C_ExternalEventURL.LaunchURL()` |  | restricted |

### Signatures

#### C_ExternalEventURL.CanShow
```lua
C_ExternalEventURL.CanShow() -> canShow: bool
```

#### C_ExternalEventURL.HasURL
```lua
C_ExternalEventURL.HasURL() -> hasURL: bool
```

#### C_ExternalEventURL.IsNew
```lua
C_ExternalEventURL.IsNew() -> isNew: bool
```

#### C_ExternalEventURL.LaunchURL
```lua
C_ExternalEventURL.LaunchURL()
```
Flags: restricted

## Events

| Event | Payload | Notes |
|---|---|---|
| `EXTERNAL_EVENT_LAUNCH_URL_RESULT` | result |  |
| `EXTERNAL_EVENT_URL_CHANGED` |  |  |

