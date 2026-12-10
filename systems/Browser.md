# Browser (`C_Browser`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Browser.CloseFullscreenBrowser()` |  | ✅ | ✅ |  |

### Signatures

#### C_Browser.CloseFullscreenBrowser
```lua
C_Browser.CloseFullscreenBrowser()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `FULLSCREEN_BROWSER_SPINNER_HIDE` |  | ✅ | ✅ |  |
| `FULLSCREEN_BROWSER_SPINNER_SHOW` |  | ✅ | ✅ |  |
| `SIMPLE_BROWSER_POPUP` | url | ✅ | ✅ |  |
| `SIMPLE_BROWSER_SOCIAL_CALLBACK_INVOKED` | url | ✅ | ✅ | unique |
| `SIMPLE_BROWSER_WEB_ERROR` | errorCode | ✅ | ✅ |  |
| `SIMPLE_BROWSER_WEB_PROXY_FAILED` |  | ✅ | ✅ |  |
| `SIMPLE_CHECKOUT_CLOSED` |  | ✅ | ✅ |  |

