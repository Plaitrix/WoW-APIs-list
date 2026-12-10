# SimpleMovieAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `EnableSubtitles(enable)` |  | ✅ | ✅ |  |
| `StartMovie(movieID, looping)` | success, returnCode | ✅ | ✅ |  |
| `StartMovieByName(movieName, looping, resolution)` | success, returnCode | ✅ | ✅ |  |
| `StopMovie()` |  | ✅ | ✅ |  |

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

