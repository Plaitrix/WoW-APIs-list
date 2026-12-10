# WorldSafeLocsUIInternal (`C_WorldSafeLocsUIInternal`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_WorldSafeLocsUIInternal.GetWorldSafeLocs()` | worldSafeLocs | ✅ | ✅ |  |

### Signatures

#### C_WorldSafeLocsUIInternal.GetWorldSafeLocs
```lua
C_WorldSafeLocsUIInternal.GetWorldSafeLocs() -> worldSafeLocs: WorldSafeLocInfo[]
```

## Tables (enums and structures)

### WorldSafeLocInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `continent` | number |  |
| `loc` | Vector3DMixin |  |
| `facing` | number |  |

