# PlayerInteractionManager (`C_PlayerInteractionManager`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_PlayerInteractionManager.ClearInteraction([type])` |  | ✅ | ✅ |  |
| `C_PlayerInteractionManager.ConfirmationInteraction([type])` |  | ✅ | ✅ |  |
| `C_PlayerInteractionManager.InteractUnit(unit, exactMatch, looseTargeting)` | success | ✅ | ✅ | restricted |
| `C_PlayerInteractionManager.IsInteractingWithNpcOfType(type)` | interacting | ✅ | ✅ |  |
| `C_PlayerInteractionManager.IsReplacingUnit()` | replacing | ✅ | ✅ |  |
| `C_PlayerInteractionManager.IsValidNPCInteraction(type)` | isValidInteraction | ✅ | ✅ |  |
| `C_PlayerInteractionManager.ReopenInteraction()` |  | ✅ | ✅ | restricted |
| `C_PlayerInteractionManager.ShardTransferConfirm()` |  | ✅ | ✅ |  |

### Signatures

#### C_PlayerInteractionManager.ClearInteraction
```lua
C_PlayerInteractionManager.ClearInteraction(type: PlayerInteractionType?)
```
Flags: secret args only when untainted

#### C_PlayerInteractionManager.ConfirmationInteraction
```lua
C_PlayerInteractionManager.ConfirmationInteraction(type: PlayerInteractionType?)
```
Flags: secret args only when untainted

#### C_PlayerInteractionManager.InteractUnit
```lua
C_PlayerInteractionManager.InteractUnit(unit: string, exactMatch: bool, looseTargeting: bool) -> success: bool
```
Flags: restricted, secret args only when untainted

#### C_PlayerInteractionManager.IsInteractingWithNpcOfType
```lua
C_PlayerInteractionManager.IsInteractingWithNpcOfType(type: PlayerInteractionType) -> interacting: bool
```
Flags: secret args only when untainted

#### C_PlayerInteractionManager.IsReplacingUnit
```lua
C_PlayerInteractionManager.IsReplacingUnit() -> replacing: bool
```

#### C_PlayerInteractionManager.IsValidNPCInteraction
```lua
C_PlayerInteractionManager.IsValidNPCInteraction(type: PlayerInteractionType) -> isValidInteraction: bool
```
Flags: secret args only when untainted

#### C_PlayerInteractionManager.ReopenInteraction
```lua
C_PlayerInteractionManager.ReopenInteraction()
```
Flags: restricted

#### C_PlayerInteractionManager.ShardTransferConfirm
```lua
C_PlayerInteractionManager.ShardTransferConfirm()
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `PLAYER_INTERACTION_MANAGER_FRAME_HIDE` | type | ✅ | ✅ |  |
| `PLAYER_INTERACTION_MANAGER_FRAME_SHOW` | type | ✅ | ✅ |  |

