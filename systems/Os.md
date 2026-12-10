# Os (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `CopyToClipboard(text, removeMarkup)` | length | ✅ | ✅ | restricted |
| `GetTimePreciseSec()` | time | ✅ | ✅ |  |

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

