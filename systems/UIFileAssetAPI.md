# UIFileAssetAPI (`C_UIFileAsset`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_UIFileAsset.GetFileID(asset)` | assetFileID | ✅ | ✅ |  |
| `C_UIFileAsset.IsKnownFile(asset)` | isValid | ✅ | ✅ |  |
| `C_UIFileAsset.IsLooseFile(asset)` | isLooseFile | ✅ | ✅ |  |

### Signatures

#### C_UIFileAsset.GetFileID
> Returns the numeric file ID associated with a file asset.
```lua
C_UIFileAsset.GetFileID(asset: FileAsset) -> assetFileID: fileID?
```
Flags: secret args only when untainted

#### C_UIFileAsset.IsKnownFile
> Determines whether a file asset is known to the client, either as a shipped asset or a locally existing loose file.
```lua
C_UIFileAsset.IsKnownFile(asset: FileAsset) -> isValid: bool
```
Flags: secret args only when untainted

#### C_UIFileAsset.IsLooseFile
> Determines whether a file asset refers to a known loose (local) file.
```lua
C_UIFileAsset.IsLooseFile(asset: FileAsset) -> isLooseFile: bool
```
Flags: secret args only when untainted

