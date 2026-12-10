# Cinematic (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `CinematicFinished(movieType, userCanceled, didError)` |  |  |
| `CinematicStarted(movieType, movieID, canCancel)` |  |  |
| `GetCurrentCinematicSummary()` | summary |  |
| `InCinematic()` | inCinematic |  |
| `MouseOverrideCinematicDisable(doOverride)` |  |  |
| `OpeningCinematic()` |  |  |
| `StopCinematic()` |  |  |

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

| Event | Payload | Notes |
|---|---|---|
| `CINEMATIC_START` | canBeCancelled, forcedAspectRatio |  |
| `CINEMATIC_STOP` |  |  |
| `HIDE_SUBTITLE` |  |  |
| `PLAY_MOVIE` | movieID |  |
| `SHOW_SUBTITLE` | subtitle, sender |  |
| `STOP_MOVIE` |  |  |

