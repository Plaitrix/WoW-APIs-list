# CinematicList (`C_CinematicList`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_CinematicList.GetUICinematicList()` | cinematics | ✅ | ✅ |  |

### Signatures

#### C_CinematicList.GetUICinematicList
```lua
C_CinematicList.GetUICinematicList() -> cinematics: UICinematic[]
```

## Tables (enums and structures)

### UICinematic (Structure)
| Field | Type | Notes |
|---|---|---|
| `expansion` | number |  |
| `movieIDs` | number[] |  |
| `buttonUpAtlas` | textureAtlas |  |
| `buttonDownAtlas` | textureAtlas |  |
| `title` | string? |  |
| `disableAutoPlay` | bool |  |
| `orderID` | number |  |

