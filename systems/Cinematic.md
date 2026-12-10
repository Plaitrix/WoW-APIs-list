# Cinematic (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `CinematicFinished(movieType, userCanceled, didError)` |  | ✅ | ✅ |  |
| `CinematicStarted(movieType, movieID, canCancel)` |  | ✅ | ✅ |  |
| `GetCurrentCinematicSummary()` | summary | ✅ | ✅ |  |
| `InCinematic()` | inCinematic | ✅ | ✅ |  |
| `MouseOverrideCinematicDisable(doOverride)` |  | ✅ | ✅ |  |
| `OpeningCinematic()` |  | ✅ | ✅ |  |
| `StopCinematic()` |  | ✅ | ✅ |  |

### Signatures

#### CinematicFinished
```lua
CinematicFinished(movieType: CinematicType, userCanceled: bool, didError: bool)
```
Flags: secret args only when untainted

#### CinematicStarted
```lua
CinematicStarted(movieType: CinematicType, movieID: number, canCancel: bool)
```
Flags: secret args only when untainted

#### GetCurrentCinematicSummary
```lua
GetCurrentCinematicSummary() -> summary: cstring
```

#### InCinematic
```lua
InCinematic() -> inCinematic: bool
```

#### MouseOverrideCinematicDisable
```lua
MouseOverrideCinematicDisable(doOverride: bool)
```
Flags: secret args only when untainted

#### OpeningCinematic
```lua
OpeningCinematic()
```

#### StopCinematic
```lua
StopCinematic()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `CINEMATIC_START` | canBeCancelled, forcedAspectRatio | ✅ | ✅ |  |
| `CINEMATIC_STOP` |  | ✅ | ✅ |  |
| `HIDE_SUBTITLE` |  | ✅ | ✅ |  |
| `PLAY_MOVIE` | movieID | ✅ | ✅ |  |
| `SHOW_SUBTITLE` | subtitle, sender | ✅ | ✅ |  |
| `STOP_MOVIE` |  | ✅ | ✅ |  |

