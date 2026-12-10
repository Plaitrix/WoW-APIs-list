# SystemInfo (`C_System`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_System.GetFrameStack()` | objects | ✅ | ✅ |  |

### Signatures

#### C_System.GetFrameStack
```lua
C_System.GetFrameStack() -> objects: ScriptRegion[]
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `CAPTUREFRAMES_FAILED` |  | ✅ | ✅ |  |
| `CAPTUREFRAMES_SUCCEEDED` |  | ✅ | ✅ |  |
| `DISABLE_TAXI_BENCHMARK` |  | ✅ | ✅ |  |
| `ENABLE_TAXI_BENCHMARK` |  | ✅ | ✅ |  |
| `FIRST_FRAME_RENDERED` |  | ✅ | ✅ | unique |
| `GENERIC_ERROR` | errorMessage | ✅ | ✅ |  |
| `GLOBAL_MOUSE_DOWN` | button | ✅ | ✅ |  |
| `GLOBAL_MOUSE_UP` | button | ✅ | ✅ |  |
| `GLOBAL_REGION_MOUSE_DOWN` | region, button | ✅ | ✅ |  |
| `GLOBAL_REGION_MOUSE_UP` | region, button | ✅ | ✅ |  |
| `INITIAL_HOTFIXES_APPLIED` |  | ✅ | ✅ |  |
| `LOC_RESULT` | result | ✅ | ✅ |  |
| `LOGOUT_CANCEL` |  | ✅ | ✅ |  |
| `PLAYER_CAMPING` |  | ✅ | ✅ |  |
| `PLAYER_ENTERING_WORLD` | isInitialLogin, isReloadingUi | ✅ | ✅ |  |
| `PLAYER_LEAVING_WORLD` |  | ✅ | ✅ |  |
| `PLAYER_LOGIN` |  | ✅ | ✅ |  |
| `PLAYER_LOGOUT` |  | ✅ | ✅ |  |
| `PLAYER_QUITING` |  | ✅ | ✅ |  |
| `SEARCH_DB_LOADED` |  | ✅ | ✅ |  |
| `SHARD_TRANSFER` |  | ✅ | ✅ |  |
| `SHARD_TRANSFER_CANCELLED` |  | ✅ | ✅ |  |
| `SHARD_TRANSFER_IMMINENT` |  | ✅ | ✅ |  |
| `STREAMING_ICON` | streamingStatus | ✅ | ✅ |  |
| `SYSMSG` | string, r, g, b | ✅ | ✅ |  |
| `TIME_PLAYED_MSG` | totalTimePlayed, timePlayedThisLevel | ✅ | ✅ |  |
| `UI_ERROR_MESSAGE` | errorType, message | ✅ | ✅ | unique |
| `UI_ERROR_POPUP` | errorType, message | ✅ | ✅ | unique |
| `UI_INFO_MESSAGE` | errorType, message | ✅ | ✅ | unique |
| `VARIABLES_LOADED` |  | ✅ | ✅ |  |
| `WOW_MOUSE_NOT_FOUND` |  | ✅ | ✅ |  |

