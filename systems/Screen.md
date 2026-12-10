# Screen (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetDefaultScale()` | scale | ✅ | ✅ |  |
| `GetPhysicalScreenSize()` | sizeX, sizeY | ✅ | ✅ |  |
| `GetScreenDPIScale()` | scale | ✅ | ✅ |  |
| `GetScreenHeight()` | height | ✅ | ✅ |  |
| `GetScreenWidth()` | width | ✅ | ✅ |  |

### Signatures

#### GetDefaultScale
```lua
GetDefaultScale() -> scale: number
```

#### GetPhysicalScreenSize
```lua
GetPhysicalScreenSize() -> sizeX: number, sizeY: number
```

#### GetScreenDPIScale
```lua
GetScreenDPIScale() -> scale: number
```

#### GetScreenHeight
```lua
GetScreenHeight() -> height: number
```

#### GetScreenWidth
```lua
GetScreenWidth() -> width: number
```

