# SimpleCheckboxAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `GetChecked()` | checked | ✅ | ✅ |  |
| `GetCheckedTexture()` | texture | ✅ | ✅ |  |
| `GetDisabledCheckedTexture()` | texture | ✅ | ✅ |  |
| `SetChecked(checked)` |  | ✅ | ✅ |  |
| `SetCheckedTexture(asset)` |  | ✅ | ✅ |  |
| `SetDisabledCheckedTexture(asset)` |  | ✅ | ✅ |  |

### Signatures

#### GetChecked
```lua
GetChecked() -> checked: bool
```

#### GetCheckedTexture
```lua
GetCheckedTexture() -> texture: SimpleTexture
```

#### GetDisabledCheckedTexture
```lua
GetDisabledCheckedTexture() -> texture: SimpleTexture
```

#### SetChecked
```lua
SetChecked(checked: bool)
```
Flags: secret args only when untainted

#### SetCheckedTexture
```lua
SetCheckedTexture(asset: TextureAsset)
```
Flags: secret args only when untainted

#### SetDisabledCheckedTexture
```lua
SetDisabledCheckedTexture(asset: TextureAsset)
```
Flags: secret args only when untainted

