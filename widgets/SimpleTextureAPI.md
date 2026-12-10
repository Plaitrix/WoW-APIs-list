# SimpleTextureAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `AddMaskTexture(mask)` |  | ✅ | ✅ |  |
| `GetMaskTexture(index)` | mask | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Hierarchy |
| `GetNumMaskTextures()` | count | ✅ | ✅ | secret for aspect: Enum.SecretAspect.Hierarchy |
| `RemoveMaskTexture(mask)` |  | ✅ | ✅ |  |

### Signatures

#### AddMaskTexture
```lua
AddMaskTexture(mask: SimpleMaskTexture)
```
Flags: secret args only when untainted

#### GetMaskTexture
```lua
GetMaskTexture(index: luaIndex) -> mask: SimpleMaskTexture
```
Flags: secret for aspect: Enum.SecretAspect.Hierarchy, secret args only when untainted

#### GetNumMaskTextures
```lua
GetNumMaskTextures() -> count: size
```
Flags: secret for aspect: Enum.SecretAspect.Hierarchy

#### RemoveMaskTexture
```lua
RemoveMaskTexture(mask: SimpleMaskTexture)
```
Flags: secret args only when untainted

