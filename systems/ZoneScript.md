# ZoneScript (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `GetAreaText()` | text |  |
| `GetMinimapZoneText()` | text |  |
| `GetRealZoneText([mapID])` | text |  |
| `GetSubZoneText()` | text |  |
| `GetZoneText()` | text |  |

### Signatures

#### GetAreaText
```lua
GetAreaText() -> text: cstring
```

#### GetMinimapZoneText
```lua
GetMinimapZoneText() -> text: cstring
```

#### GetRealZoneText
```lua
GetRealZoneText(mapID: number?) -> text: cstring
```
Flags: secret args only when untainted

#### GetSubZoneText
```lua
GetSubZoneText() -> text: cstring
```

#### GetZoneText
```lua
GetZoneText() -> text: cstring
```

