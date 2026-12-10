# Os (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `CopyToClipboard(text, removeMarkup)` | length | restricted |
| `GetTimePreciseSec()` | time |  |

### Signatures

#### CopyToClipboard
```lua
CopyToClipboard(text: cstring, removeMarkup: bool) -> length: number
```
Flags: restricted, secret args only when untainted

#### GetTimePreciseSec
```lua
GetTimePreciseSec() -> time: number
```

