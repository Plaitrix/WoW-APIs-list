# URL (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `LaunchURL(url)` |  | restricted |
| `LoadURLIndex(index, [param])` |  |  |

### Signatures

#### LaunchURL
```lua
LaunchURL(url: cstring)
```
Flags: restricted, secret args only when untainted

#### LoadURLIndex
```lua
LoadURLIndex(index: number, param: number?)
```
Flags: secret args only when untainted

