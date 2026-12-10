# SimpleCheckboxAPI (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `GetChecked()` | checked |  |
| `GetCheckedTexture()` | texture |  |
| `GetDisabledCheckedTexture()` | texture |  |
| `SetChecked(checked)` |  |  |
| `SetCheckedTexture(asset)` |  |  |
| `SetDisabledCheckedTexture(asset)` |  |  |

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

