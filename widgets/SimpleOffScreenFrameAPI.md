# SimpleOffScreenFrameAPI (global functions)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `ApplySnapshot(texture, snapshotID)` | success | ✅ | ✅ |  |
| `Flush()` |  | ✅ | ✅ |  |
| `GetMaxSnapshots()` | maxSnapshots | ✅ | ✅ |  |
| `IsSnapshotValid(snapshotID)` | isValid | ✅ | ✅ |  |
| `SetMaxSnapshots(maxSnapshots)` |  | ✅ | ✅ |  |
| `TakeSnapshot()` | snapshotID | ✅ | ✅ |  |
| `TestPrintToFile(snapshotID, filename)` | success | ✅ | ✅ |  |
| `UsesNPOT()` | usesNPOT | ✅ | ✅ |  |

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

