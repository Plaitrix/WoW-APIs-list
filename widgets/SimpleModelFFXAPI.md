# SimpleModelFFXAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `AddCharacterLight([index], light)` |  | ✅ | ✅ |  |
| `AddLight([index], light)` |  | ✅ | ✅ |  |
| `AddPetLight([index], light)` |  | ✅ | ✅ |  |
| `ResetLights()` |  | ✅ | ✅ |  |

### Signatures

#### AddCharacterLight
```lua
AddCharacterLight(index: number?, light: ModelLight)
```
Flags: secret args only when untainted

#### AddLight
```lua
AddLight(index: number?, light: ModelLight)
```
Flags: secret args only when untainted

#### AddPetLight
```lua
AddPetLight(index: number?, light: ModelLight)
```
Flags: secret args only when untainted

#### ResetLights
```lua
ResetLights()
```

