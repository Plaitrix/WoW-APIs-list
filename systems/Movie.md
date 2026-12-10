# Movie (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `CancelPreloadingMovie(movieId)` |  | ✅ | ✅ |  |
| `GetMovieDownloadProgress(movieId)` | inProgress, downloaded, total | ✅ | ✅ |  |
| `IsMovieLocal(movieId)` | isLocal | ✅ | ✅ |  |
| `IsMoviePlayable(movieId)` | isPlayable | ✅ | ✅ |  |
| `IsMovieReadable(movieId)` | readable | ✅ | ✅ |  |
| `PreloadMovie(movieId)` |  | ✅ | ✅ |  |

### Signatures

#### CancelPreloadingMovie
```lua
CancelPreloadingMovie(movieId: number)
```
Flags: secret args only when untainted

#### GetMovieDownloadProgress
```lua
GetMovieDownloadProgress(movieId: number) -> inProgress: bool, downloaded: BigUInteger, total: BigUInteger
```
Flags: secret args only when untainted

#### IsMovieLocal
```lua
IsMovieLocal(movieId: number) -> isLocal: bool
```
Flags: secret args only when untainted

#### IsMoviePlayable
```lua
IsMoviePlayable(movieId: number) -> isPlayable: bool
```
Flags: secret args only when untainted

#### IsMovieReadable
```lua
IsMovieReadable(movieId: number) -> readable: bool
```
Flags: secret args only when untainted

#### PreloadMovie
```lua
PreloadMovie(movieId: number)
```
Flags: secret args only when untainted

