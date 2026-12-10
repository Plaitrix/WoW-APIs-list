# SimpleTextureAPI (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `AddMaskTexture(mask)` |  |  |
| `GetMaskTexture(index)` | mask | secret for aspect: Enum.SecretAspect.Hierarchy |
| `GetNumMaskTextures()` | count | secret for aspect: Enum.SecretAspect.Hierarchy |
| `RemoveMaskTexture(mask)` |  |  |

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

