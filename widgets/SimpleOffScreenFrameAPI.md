# SimpleOffScreenFrameAPI (global functions)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `ApplySnapshot(texture, snapshotID)` | success |  |
| `Flush()` |  |  |
| `GetMaxSnapshots()` | maxSnapshots |  |
| `IsSnapshotValid(snapshotID)` | isValid |  |
| `SetMaxSnapshots(maxSnapshots)` |  |  |
| `TakeSnapshot()` | snapshotID |  |
| `TestPrintToFile(snapshotID, filename)` | success |  |
| `UsesNPOT()` | usesNPOT |  |

### Signatures

#### ApplySnapshot
```lua
ApplySnapshot(texture: SimpleTexture, snapshotID: number) -> success: bool
```
Flags: secret args only when untainted

#### Flush
```lua
Flush()
```

#### GetMaxSnapshots
```lua
GetMaxSnapshots() -> maxSnapshots: number
```

#### IsSnapshotValid
```lua
IsSnapshotValid(snapshotID: number) -> isValid: bool
```
Flags: secret args only when untainted

#### SetMaxSnapshots
```lua
SetMaxSnapshots(maxSnapshots: number)
```
Flags: secret args only when untainted

#### TakeSnapshot
```lua
TakeSnapshot() -> snapshotID: number?
```

#### TestPrintToFile
> Unavailable in public builds
```lua
TestPrintToFile(snapshotID: number, filename: cstring) -> success: bool
```
Flags: secret args only when untainted

#### UsesNPOT
```lua
UsesNPOT() -> usesNPOT: bool?
```

