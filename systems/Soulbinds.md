# Soulbinds (`C_Soulbinds`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Soulbinds.ActivateSoulbind(soulbindID)` |  | ✅ | ✅ |  |
| `C_Soulbinds.CanActivateSoulbind(soulbindID)` | result, errorDescription | ✅ | ✅ |  |
| `C_Soulbinds.CanModifySoulbind()` | result | ✅ | ✅ |  |
| `C_Soulbinds.CanResetConduitsInSoulbind(soulbindID)` | result, errorDescription | ✅ | ✅ |  |
| `C_Soulbinds.CanSwitchActiveSoulbindTreeBranch()` | result | ✅ | ✅ |  |
| `C_Soulbinds.CloseUI()` |  | ✅ | ✅ |  |
| `C_Soulbinds.CommitPendingConduitsInSoulbind(soulbindID)` |  | ✅ | ✅ |  |
| `C_Soulbinds.FindNodeIDActuallyInstalled(soulbindID, conduitID)` | nodeID | ✅ | ✅ |  |
| `C_Soulbinds.FindNodeIDAppearingInstalled(soulbindID, conduitID)` | nodeID | ✅ | ✅ |  |
| `C_Soulbinds.FindNodeIDPendingInstall(soulbindID, conduitID)` | nodeID | ✅ | ✅ |  |
| `C_Soulbinds.FindNodeIDPendingUninstall(soulbindID, conduitID)` | nodeID | ✅ | ✅ |  |
| `C_Soulbinds.GetActiveSoulbindID()` | soulbindID | ✅ | ✅ |  |
| `C_Soulbinds.GetConduitCollection(conduitType)` | collectionData | ✅ | ✅ |  |
| `C_Soulbinds.GetConduitCollectionCount()` | count | ✅ | ✅ |  |
| `C_Soulbinds.GetConduitCollectionData(conduitID)` | collectionData | ✅ | ✅ |  |
| `C_Soulbinds.GetConduitCollectionDataAtCursor()` | collectionData | ✅ | ✅ |  |
| `C_Soulbinds.GetConduitCollectionDataByVirtualID(virtualID)` | collectionData | ✅ | ✅ |  |
| `C_Soulbinds.GetConduitDisplayed(nodeID)` | conduitID | ✅ | ✅ |  |
| `C_Soulbinds.GetConduitHyperlink(conduitID, rank)` | link | ✅ | ✅ |  |
| `C_Soulbinds.GetConduitIDPendingInstall(nodeID)` | conduitID | ✅ | ✅ |  |
| `C_Soulbinds.GetConduitQuality(conduitID, rank)` | quality | ✅ | ✅ |  |
| `C_Soulbinds.GetConduitRank(conduitID)` | conduitRank | ✅ | ✅ |  |
| `C_Soulbinds.GetConduitSpellID(conduitID, conduitRank)` | spellID | ✅ | ✅ |  |
| `C_Soulbinds.GetInstalledConduitID(nodeID)` | conduitID | ✅ | ✅ |  |
| `C_Soulbinds.GetNode(nodeID)` | node | ✅ | ✅ |  |
| `C_Soulbinds.GetSoulbindData(soulbindID)` | data | ✅ | ✅ |  |
| `C_Soulbinds.GetSpecsAssignedToSoulbind(soulbindID)` | specIDs | ✅ | ✅ |  |
| `C_Soulbinds.GetTree(treeID)` | tree | ✅ | ✅ |  |
| `C_Soulbinds.HasAnyInstalledConduitInSoulbind(soulbindID)` | result | ✅ | ✅ |  |
| `C_Soulbinds.HasAnyPendingConduits()` | result | ✅ | ✅ |  |
| `C_Soulbinds.HasPendingConduitsInSoulbind(soulbindID)` | result | ✅ | ✅ |  |
| `C_Soulbinds.IsConduitInstalled(nodeID)` | result | ✅ | ✅ |  |
| `C_Soulbinds.IsConduitInstalledInSoulbind(soulbindID, conduitID)` | result | ✅ | ✅ |  |
| `C_Soulbinds.IsItemConduitByItemInfo(itemInfo)` | result | ✅ | ✅ |  |
| `C_Soulbinds.IsNodePendingModify(nodeID)` | result | ✅ | ✅ |  |
| `C_Soulbinds.IsUnselectedConduitPendingInSoulbind(soulbindID)` | result | ✅ | ✅ |  |
| `C_Soulbinds.ModifyNode(nodeID, conduitID, type)` |  | ✅ | ✅ |  |
| `C_Soulbinds.SelectNode(nodeID)` |  | ✅ | ✅ |  |
| `C_Soulbinds.UnmodifyNode(nodeID)` |  | ✅ | ✅ |  |

### Signatures

#### C_Soulbinds.ActivateSoulbind
```lua
C_Soulbinds.ActivateSoulbind(soulbindID: number)
```
Flags: secret args only when untainted

#### C_Soulbinds.CanActivateSoulbind
```lua
C_Soulbinds.CanActivateSoulbind(soulbindID: number) -> result: bool, errorDescription: cstring?
```
Flags: secret args only when untainted

#### C_Soulbinds.CanModifySoulbind
```lua
C_Soulbinds.CanModifySoulbind() -> result: bool
```

#### C_Soulbinds.CanResetConduitsInSoulbind
```lua
C_Soulbinds.CanResetConduitsInSoulbind(soulbindID: number) -> result: bool, errorDescription: cstring?
```
Flags: secret args only when untainted

#### C_Soulbinds.CanSwitchActiveSoulbindTreeBranch
```lua
C_Soulbinds.CanSwitchActiveSoulbindTreeBranch() -> result: bool
```

#### C_Soulbinds.CloseUI
```lua
C_Soulbinds.CloseUI()
```

#### C_Soulbinds.CommitPendingConduitsInSoulbind
```lua
C_Soulbinds.CommitPendingConduitsInSoulbind(soulbindID: number)
```
Flags: secret args only when untainted

#### C_Soulbinds.FindNodeIDActuallyInstalled
```lua
C_Soulbinds.FindNodeIDActuallyInstalled(soulbindID: number, conduitID: number) -> nodeID: number
```
Flags: secret args only when untainted

#### C_Soulbinds.FindNodeIDAppearingInstalled
```lua
C_Soulbinds.FindNodeIDAppearingInstalled(soulbindID: number, conduitID: number) -> nodeID: number
```
Flags: secret args only when untainted

#### C_Soulbinds.FindNodeIDPendingInstall
```lua
C_Soulbinds.FindNodeIDPendingInstall(soulbindID: number, conduitID: number) -> nodeID: number
```
Flags: secret args only when untainted

#### C_Soulbinds.FindNodeIDPendingUninstall
```lua
C_Soulbinds.FindNodeIDPendingUninstall(soulbindID: number, conduitID: number) -> nodeID: number
```
Flags: secret args only when untainted

#### C_Soulbinds.GetActiveSoulbindID
```lua
C_Soulbinds.GetActiveSoulbindID() -> soulbindID: number
```

#### C_Soulbinds.GetConduitCollection
```lua
C_Soulbinds.GetConduitCollection(conduitType: SoulbindConduitType) -> collectionData: ConduitCollectionData[]
```
Flags: secret args only when untainted

#### C_Soulbinds.GetConduitCollectionCount
```lua
C_Soulbinds.GetConduitCollectionCount() -> count: number
```

#### C_Soulbinds.GetConduitCollectionData
```lua
C_Soulbinds.GetConduitCollectionData(conduitID: number) -> collectionData: ConduitCollectionData?
```
Flags: secret args only when untainted

#### C_Soulbinds.GetConduitCollectionDataAtCursor
```lua
C_Soulbinds.GetConduitCollectionDataAtCursor() -> collectionData: ConduitCollectionData?
```

#### C_Soulbinds.GetConduitCollectionDataByVirtualID
```lua
C_Soulbinds.GetConduitCollectionDataByVirtualID(virtualID: number) -> collectionData: ConduitCollectionData?
```
Flags: secret args only when untainted

#### C_Soulbinds.GetConduitDisplayed
```lua
C_Soulbinds.GetConduitDisplayed(nodeID: number) -> conduitID: number
```
Flags: secret args only when untainted

#### C_Soulbinds.GetConduitHyperlink
```lua
C_Soulbinds.GetConduitHyperlink(conduitID: number, rank: number) -> link: cstring
```
Flags: secret args only when untainted

#### C_Soulbinds.GetConduitIDPendingInstall
```lua
C_Soulbinds.GetConduitIDPendingInstall(nodeID: number) -> conduitID: number
```
Flags: secret args only when untainted

#### C_Soulbinds.GetConduitQuality
```lua
C_Soulbinds.GetConduitQuality(conduitID: number, rank: number) -> quality: number
```
Flags: secret args only when untainted

#### C_Soulbinds.GetConduitRank
```lua
C_Soulbinds.GetConduitRank(conduitID: number) -> conduitRank: number
```
Flags: secret args only when untainted

#### C_Soulbinds.GetConduitSpellID
```lua
C_Soulbinds.GetConduitSpellID(conduitID: number, conduitRank: number) -> spellID: number
```
Flags: secret args only when untainted

#### C_Soulbinds.GetInstalledConduitID
```lua
C_Soulbinds.GetInstalledConduitID(nodeID: number) -> conduitID: number
```
Flags: secret args only when untainted

#### C_Soulbinds.GetNode
```lua
C_Soulbinds.GetNode(nodeID: number) -> node: SoulbindNode
```
Flags: secret args only when untainted

#### C_Soulbinds.GetSoulbindData
```lua
C_Soulbinds.GetSoulbindData(soulbindID: number) -> data: SoulbindData
```
Flags: secret args only when untainted

#### C_Soulbinds.GetSpecsAssignedToSoulbind
```lua
C_Soulbinds.GetSpecsAssignedToSoulbind(soulbindID: number) -> specIDs: number[]
```
Flags: secret args only when untainted

#### C_Soulbinds.GetTree
```lua
C_Soulbinds.GetTree(treeID: number) -> tree: SoulbindTree
```
Flags: secret args only when untainted

#### C_Soulbinds.HasAnyInstalledConduitInSoulbind
```lua
C_Soulbinds.HasAnyInstalledConduitInSoulbind(soulbindID: number) -> result: bool
```
Flags: secret args only when untainted

#### C_Soulbinds.HasAnyPendingConduits
```lua
C_Soulbinds.HasAnyPendingConduits() -> result: bool
```

#### C_Soulbinds.HasPendingConduitsInSoulbind
```lua
C_Soulbinds.HasPendingConduitsInSoulbind(soulbindID: number) -> result: bool
```
Flags: secret args only when untainted

#### C_Soulbinds.IsConduitInstalled
```lua
C_Soulbinds.IsConduitInstalled(nodeID: number) -> result: bool
```
Flags: secret args only when untainted

#### C_Soulbinds.IsConduitInstalledInSoulbind
```lua
C_Soulbinds.IsConduitInstalledInSoulbind(soulbindID: number, conduitID: number) -> result: bool
```
Flags: secret args only when untainted

#### C_Soulbinds.IsItemConduitByItemInfo
```lua
C_Soulbinds.IsItemConduitByItemInfo(itemInfo: ItemInfo) -> result: bool
```
Flags: secret args only when untainted

#### C_Soulbinds.IsNodePendingModify
```lua
C_Soulbinds.IsNodePendingModify(nodeID: number) -> result: bool
```
Flags: secret args only when untainted

#### C_Soulbinds.IsUnselectedConduitPendingInSoulbind
```lua
C_Soulbinds.IsUnselectedConduitPendingInSoulbind(soulbindID: number) -> result: bool
```
Flags: secret args only when untainted

#### C_Soulbinds.ModifyNode
```lua
C_Soulbinds.ModifyNode(nodeID: number, conduitID: number, type: SoulbindConduitTransactionType)
```
Flags: secret args only when untainted

#### C_Soulbinds.SelectNode
```lua
C_Soulbinds.SelectNode(nodeID: number)
```
Flags: secret args only when untainted

#### C_Soulbinds.UnmodifyNode
```lua
C_Soulbinds.UnmodifyNode(nodeID: number)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `SOULBIND_ACTIVATED` | soulbindID | ✅ | ✅ |  |
| `SOULBIND_CONDUIT_COLLECTION_CLEARED` |  | ✅ | ✅ |  |
| `SOULBIND_CONDUIT_COLLECTION_REMOVED` | conduitID | ✅ | ✅ |  |
| `SOULBIND_CONDUIT_COLLECTION_UPDATED` | collectionData | ✅ | ✅ |  |
| `SOULBIND_CONDUIT_INSTALLED` | nodeID, data | ✅ | ✅ |  |
| `SOULBIND_CONDUIT_UNINSTALLED` | nodeID, data | ✅ | ✅ |  |
| `SOULBIND_FORGE_INTERACTION_ENDED` |  | ✅ | ✅ |  |
| `SOULBIND_FORGE_INTERACTION_STARTED` |  | ✅ | ✅ |  |
| `SOULBIND_NODE_LEARNED` | nodeID | ✅ | ✅ |  |
| `SOULBIND_NODE_UNLEARNED` | nodeID | ✅ | ✅ |  |
| `SOULBIND_NODE_UPDATED` | nodeID | ✅ | ✅ |  |
| `SOULBIND_PATH_CHANGED` |  | ✅ | ✅ |  |
| `SOULBIND_PENDING_CONDUIT_CHANGED` | nodeID, conduitID | ✅ | ✅ |  |

## Tables (enums and structures)

### ConduitCollectionData (Structure)
| Field | Type | Notes |
|---|---|---|
| `conduitID` | number |  |
| `conduitRank` | number |  |
| `conduitItemLevel` | number |  |
| `conduitType` | SoulbindConduitType |  |
| `conduitSpecSetID` | number |  |
| `conduitSpecIDs` | number[] |  |
| `conduitSpecName` | cstring? |  |
| `covenantID` | number? |  |
| `conduitItemID` | number |  |

### SoulbindConduitData (Structure)
| Field | Type | Notes |
|---|---|---|
| `conduitID` | number |  |
| `conduitRank` | number |  |

### SoulbindData (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `covenantID` | number |  |
| `name` | cstring |  |
| `description` | cstring |  |
| `textureKit` | textureKit |  |
| `unlocked` | bool |  |
| `cvarIndex` | luaIndex |  |
| `tree` | SoulbindTree |  |
| `modelSceneData` | SoulbindModelSceneData |  |
| `activationSoundKitID` | number |  |
| `playerConditionReason` | cstring? |  |

### SoulbindModelSceneData (Structure)
| Field | Type | Notes |
|---|---|---|
| `creatureDisplayInfoID` | number |  |
| `modelSceneActorID` | number |  |

### SoulbindNode (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `row` | number |  |
| `column` | number |  |
| `icon` | fileID |  |
| `spellID` | number |  |
| `playerConditionReason` | cstring? |  |
| `conduitID` | number |  |
| `conduitRank` | number |  |
| `state` | SoulbindNodeState |  |
| `conduitType` | SoulbindConduitType? |  |
| `parentNodeIDs` | number[] |  |
| `failureRenownRequirement` | number? |  |
| `socketEnhanced` | bool? |  |

### SoulbindTree (Structure)
| Field | Type | Notes |
|---|---|---|
| `editable` | bool |  |
| `nodes` | SoulbindNode[] |  |

