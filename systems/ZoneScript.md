# ZoneScript (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetAreaText()` | text | ✅ | ✅ |  |
| `GetMinimapZoneText()` | text | ✅ | ✅ |  |
| `GetRealZoneText([mapID])` | text | ✅ | ✅ |  |
| `GetSubZoneText()` | text | ✅ | ✅ |  |
| `GetZoneText()` | text | ✅ | ✅ |  |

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

