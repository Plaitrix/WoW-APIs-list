# SimpleMovieAPI (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `EnableSubtitles(enable)` |  |  |
| `StartMovie(movieID, looping)` | success, returnCode |  |
| `StartMovieByName(movieName, looping, resolution)` | success, returnCode |  |
| `StopMovie()` |  |  |

### Signatures

#### EnableSubtitles
```lua
EnableSubtitles(enable: bool)
```
Flags: secret args only when untainted

#### StartMovie
```lua
StartMovie(movieID: number, looping: bool) -> success: bool, returnCode: number
```
Flags: secret args only when untainted

#### StartMovieByName
```lua
StartMovieByName(movieName: cstring, looping: bool, resolution: number) -> success: bool, returnCode: number
```
Flags: secret args only when untainted

#### StopMovie
```lua
StopMovie()
```

