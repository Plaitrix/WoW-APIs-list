# SharedTraits (`C_Traits`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Traits.CanEditConfig(configID)` | canEdit, errorMessage | ✅ | ✅ |  |
| `C_Traits.CanPurchaseRank(configID, nodeID, nodeEntryID)` | canPurchase | ✅ | ✅ |  |
| `C_Traits.CanRefundRank(configID, nodeID)` | canRefund | ✅ | ✅ |  |
| `C_Traits.CascadeRepurchaseRanks(configID, nodeID, [entryID])` | success | ✅ | ✅ |  |
| `C_Traits.ClearCascadeRepurchaseHistory(configID)` |  | ✅ | ✅ |  |
| `C_Traits.CloseTraitSystemInteraction()` |  | ✅ | ✅ |  |
| `C_Traits.CommitConfig(configID)` | success | ✅ | ✅ |  |
| `C_Traits.ConfigHasStagedChanges(configID)` | hasChanges | ✅ | ✅ |  |
| `C_Traits.GenerateImportString(configID)` | importString | ✅ | ✅ |  |
| `C_Traits.GenerateInspectImportString(target)` | importString | ✅ | ✅ |  |
| `C_Traits.GetConditionInfo(configID, condID)` | condInfo | ✅ | ✅ |  |
| `C_Traits.GetConfigIDBySystemID(systemID)` | configID | ✅ | ✅ |  |
| `C_Traits.GetConfigIDByTreeID(treeID)` | configID | ✅ | ✅ |  |
| `C_Traits.GetConfigInfo(configID)` | configInfo | ✅ | ✅ |  |
| `C_Traits.GetConfigVariationID(systemID)` | variationID | ✅ | ✅ |  |
| `C_Traits.GetConfigsByType(configType)` | configIDs | ✅ | ✅ |  |
| `C_Traits.GetDefinitionInfo(definitionID)` | definitionInfo | ✅ | ✅ |  |
| `C_Traits.GetEntryInfo(configID, entryID)` | entryInfo | ✅ | ✅ |  |
| `C_Traits.GetGroupCurrencyInfo(configID, groupIDs)` | groupCurrencyInfos | ✅ | ✅ |  |
| `C_Traits.GetGroupDisplayInfoByTreeID(treeID)` | displayInfos | ✅ | ✅ |  |
| `C_Traits.GetIncreasedTraitData(nodeID, entryID)` | itemName | ✅ | ✅ |  |
| `C_Traits.GetLoadoutSerializationVersion()` | serializationVersion | ✅ | ✅ |  |
| `C_Traits.GetMaxAvailableTraitCurrency(traitCurrencyID, limitBySourcedMax)` | maxAvailable | ✅ | ✅ |  |
| `C_Traits.GetNodeCost(configID, nodeID)` | costs | ✅ | ✅ |  |
| `C_Traits.GetNodeInfo(configID, nodeID)` | nodeInfo | ✅ | ✅ |  |
| `C_Traits.GetStagedChanges(configID)` | nodeIDsWithPurchases, nodeIDsWithRefunds, nodeIDsWithSelectionSwaps | ✅ | ✅ |  |
| `C_Traits.GetStagedChangesCost(configID)` | costs | ✅ | ✅ |  |
| `C_Traits.GetSubTreeInfo(configID, subTreeID)` | subTreeInfo | ✅ | ✅ |  |
| `C_Traits.GetSystemIDByTreeID(treeID)` | systemID | ✅ | ✅ |  |
| `C_Traits.GetTraitCurrencyForAchievement(traitCurrencyID, achievementID)` | amount | ✅ | ✅ |  |
| `C_Traits.GetTraitCurrencyInfo(traitCurrencyID)` | flags, type, currencyTypesID, icon | ✅ | ✅ |  |
| `C_Traits.GetTraitDescription(entryID, rank)` | description | ✅ | ✅ |  |
| `C_Traits.GetTraitSystemFlags(configID)` | flags | ✅ | ✅ |  |
| `C_Traits.GetTraitSystemWidgetSetID(configID)` | uiWidgetSetID | ✅ | ✅ |  |
| `C_Traits.GetTreeCurrencyInfo(configID, treeID, excludeStagedChanges)` | treeCurrencyInfo | ✅ | ✅ |  |
| `C_Traits.GetTreeHash(treeID)` | result | ✅ | ✅ |  |
| `C_Traits.GetTreeInfo(configID, treeID)` | treeInfo | ✅ | ✅ |  |
| `C_Traits.GetTreeNodes(treeID)` | nodeIDs | ✅ | ✅ |  |
| `C_Traits.HasValidInspectData()` | hasValidInspectData | ✅ | ✅ |  |
| `C_Traits.IsReadyForCommit()` | isReadyForCommit | ✅ | ✅ |  |
| `C_Traits.PurchaseAllRanks(configID, nodeID, ignoreCost)` | success | ✅ | ✅ |  |
| `C_Traits.PurchaseRank(configID, nodeID)` | success | ✅ | ✅ |  |
| `C_Traits.RefundAllRanks(configID, nodeID)` | success | ✅ | ✅ |  |
| `C_Traits.RefundRank(configID, nodeID, [clearEdges])` | success | ✅ | ✅ |  |
| `C_Traits.ResetTree(configID, treeID)` | success | ✅ | ✅ |  |
| `C_Traits.ResetTreeByCurrency(configID, treeID, traitCurrencyID)` | success | ✅ | ✅ |  |
| `C_Traits.RollbackConfig(configID)` | success | ✅ | ✅ |  |
| `C_Traits.SetSelection(configID, nodeID, [nodeEntryID], [clearEdges])` | success | ✅ | ✅ |  |
| `C_Traits.StageConfig(configID)` | success | ✅ | ✅ |  |
| `C_Traits.TalentTestUnlearnSpells()` |  | ✅ | ✅ |  |
| `C_Traits.TryPurchaseAllRanks(configID, nodeID)` | success | ✅ | ✅ |  |
| `C_Traits.TryPurchaseToNode(configID, nodeID)` | success | ✅ | ✅ |  |
| `C_Traits.TryRefundToNode(configID, nodeID, entryID)` | success | ✅ | ✅ |  |

### Signatures

#### C_Traits.CanEditConfig
> Returns whether the player can make changes to the specified talent config.
```lua
C_Traits.CanEditConfig(configID: number) -> canEdit: bool, errorMessage: cstring
```
Flags: secret args only when untainted

#### C_Traits.CanPurchaseRank
```lua
C_Traits.CanPurchaseRank(configID: number, nodeID: number, nodeEntryID: number) -> canPurchase: bool
```
Flags: secret args only when untainted

#### C_Traits.CanRefundRank
```lua
C_Traits.CanRefundRank(configID: number, nodeID: number) -> canRefund: bool
```
Flags: secret args only when untainted

#### C_Traits.CascadeRepurchaseRanks
```lua
C_Traits.CascadeRepurchaseRanks(configID: number, nodeID: number, entryID: number?) -> success: bool
```
Flags: secret args only when untainted

#### C_Traits.ClearCascadeRepurchaseHistory
```lua
C_Traits.ClearCascadeRepurchaseHistory(configID: number)
```
Flags: secret args only when untainted

#### C_Traits.CloseTraitSystemInteraction
```lua
C_Traits.CloseTraitSystemInteraction()
```

#### C_Traits.CommitConfig
```lua
C_Traits.CommitConfig(configID: number) -> success: bool
```
Flags: secret args only when untainted

#### C_Traits.ConfigHasStagedChanges
```lua
C_Traits.ConfigHasStagedChanges(configID: number) -> hasChanges: bool
```
Flags: secret args only when untainted

#### C_Traits.GenerateImportString
```lua
C_Traits.GenerateImportString(configID: number) -> importString: string
```
Flags: secret args only when untainted

#### C_Traits.GenerateInspectImportString
```lua
C_Traits.GenerateInspectImportString(target: cstring) -> importString: string
```
Flags: secret args only when untainted

#### C_Traits.GetConditionInfo
```lua
C_Traits.GetConditionInfo(configID: number, condID: number) -> condInfo: TraitCondInfo
```
Flags: secret args only when untainted

#### C_Traits.GetConfigIDBySystemID
```lua
C_Traits.GetConfigIDBySystemID(systemID: number) -> configID: number
```
Flags: secret args only when untainted

#### C_Traits.GetConfigIDByTreeID
```lua
C_Traits.GetConfigIDByTreeID(treeID: number) -> configID: number
```
Flags: secret args only when untainted

#### C_Traits.GetConfigInfo
```lua
C_Traits.GetConfigInfo(configID: number) -> configInfo: TraitConfigInfo
```
Flags: secret args only when untainted

#### C_Traits.GetConfigVariationID
```lua
C_Traits.GetConfigVariationID(systemID: number) -> variationID: number
```
Flags: secret args only when untainted

#### C_Traits.GetConfigsByType
```lua
C_Traits.GetConfigsByType(configType: TraitConfigType) -> configIDs: number[]
```
Flags: secret args only when untainted

#### C_Traits.GetDefinitionInfo
```lua
C_Traits.GetDefinitionInfo(definitionID: number) -> definitionInfo: TraitDefinitionInfo
```
Flags: secret args only when untainted

#### C_Traits.GetEntryInfo
```lua
C_Traits.GetEntryInfo(configID: number, entryID: number) -> entryInfo: TraitEntryInfo
```
Flags: secret args only when untainted

#### C_Traits.GetGroupCurrencyInfo
```lua
C_Traits.GetGroupCurrencyInfo(configID: number, groupIDs: number[]) -> groupCurrencyInfos: GroupCurrencyInfo[]
```
Flags: secret args only when untainted

#### C_Traits.GetGroupDisplayInfoByTreeID
```lua
C_Traits.GetGroupDisplayInfoByTreeID(treeID: number) -> displayInfos: TraitGroupDisplayInfo[]
```
Flags: secret args only when untainted

#### C_Traits.GetIncreasedTraitData
```lua
C_Traits.GetIncreasedTraitData(nodeID: number, entryID: number) -> itemName: IncreasedTraitData[]
```
Flags: secret args only when untainted

#### C_Traits.GetLoadoutSerializationVersion
```lua
C_Traits.GetLoadoutSerializationVersion() -> serializationVersion: number
```

#### C_Traits.GetMaxAvailableTraitCurrency
```lua
C_Traits.GetMaxAvailableTraitCurrency(traitCurrencyID: number, limitBySourcedMax: bool) -> maxAvailable: number
```
Flags: secret args only when untainted

#### C_Traits.GetNodeCost
```lua
C_Traits.GetNodeCost(configID: number, nodeID: number) -> costs: TraitCurrencyCost[]
```
Flags: secret args only when untainted

#### C_Traits.GetNodeInfo
```lua
C_Traits.GetNodeInfo(configID: number, nodeID: number) -> nodeInfo: TraitNodeInfo
```
Flags: secret args only when untainted

#### C_Traits.GetStagedChanges
> Returns IDs of Trait Nodes with pending changes, grouped by the type of change; Returns nothing if there are no pending changes
```lua
C_Traits.GetStagedChanges(configID: number) -> nodeIDsWithPurchases: number[], nodeIDsWithRefunds: number[], nodeIDsWithSelectionSwaps: number[]
```
Flags: secret args only when untainted

#### C_Traits.GetStagedChangesCost
```lua
C_Traits.GetStagedChangesCost(configID: number) -> costs: TraitCurrencyCost[]
```
Flags: secret args only when untainted

#### C_Traits.GetSubTreeInfo
```lua
C_Traits.GetSubTreeInfo(configID: number, subTreeID: number) -> subTreeInfo: TraitSubTreeInfo
```
Flags: secret args only when untainted

#### C_Traits.GetSystemIDByTreeID
```lua
C_Traits.GetSystemIDByTreeID(treeID: number) -> systemID: number
```
Flags: secret args only when untainted

#### C_Traits.GetTraitCurrencyForAchievement
```lua
C_Traits.GetTraitCurrencyForAchievement(traitCurrencyID: number, achievementID: number) -> amount: number
```
Flags: secret args only when untainted

#### C_Traits.GetTraitCurrencyInfo
```lua
C_Traits.GetTraitCurrencyInfo(traitCurrencyID: number) -> flags: number, type: number, currencyTypesID: number?, icon: number?
```
Flags: secret args only when untainted

#### C_Traits.GetTraitDescription
```lua
C_Traits.GetTraitDescription(entryID: number, rank: number) -> description: string
```
Flags: secret args only when untainted

#### C_Traits.GetTraitSystemFlags
```lua
C_Traits.GetTraitSystemFlags(configID: number) -> flags: number
```
Flags: secret args only when untainted

#### C_Traits.GetTraitSystemWidgetSetID
```lua
C_Traits.GetTraitSystemWidgetSetID(configID: number) -> uiWidgetSetID: number
```
Flags: secret args only when untainted

#### C_Traits.GetTreeCurrencyInfo
```lua
C_Traits.GetTreeCurrencyInfo(configID: number, treeID: number, excludeStagedChanges: bool) -> treeCurrencyInfo: TreeCurrencyInfo[]
```
Flags: secret args only when untainted

#### C_Traits.GetTreeHash
```lua
C_Traits.GetTreeHash(treeID: number) -> result: number[]
```
Flags: secret args only when untainted

#### C_Traits.GetTreeInfo
```lua
C_Traits.GetTreeInfo(configID: number, treeID: number) -> treeInfo: TraitTreeInfo
```
Flags: secret args only when untainted

#### C_Traits.GetTreeNodes
> Returns a list of nodeIDs, sorted ascending, for a given treeID. Contains nodes for all class specializations.
```lua
C_Traits.GetTreeNodes(treeID: number) -> nodeIDs: number[]
```
Flags: secret args only when untainted

#### C_Traits.HasValidInspectData
```lua
C_Traits.HasValidInspectData() -> hasValidInspectData: bool
```

#### C_Traits.IsReadyForCommit
```lua
C_Traits.IsReadyForCommit() -> isReadyForCommit: bool
```

#### C_Traits.PurchaseAllRanks
```lua
C_Traits.PurchaseAllRanks(configID: number, nodeID: number, ignoreCost: bool) -> success: bool
```
Flags: secret args only when untainted

#### C_Traits.PurchaseRank
```lua
C_Traits.PurchaseRank(configID: number, nodeID: number) -> success: bool
```
Flags: secret args only when untainted

#### C_Traits.RefundAllRanks
```lua
C_Traits.RefundAllRanks(configID: number, nodeID: number) -> success: bool
```
Flags: secret args only when untainted

#### C_Traits.RefundRank
```lua
C_Traits.RefundRank(configID: number, nodeID: number, clearEdges: bool?) -> success: bool
```
Flags: secret args only when untainted

#### C_Traits.ResetTree
```lua
C_Traits.ResetTree(configID: number, treeID: number) -> success: bool
```
Flags: secret args only when untainted

#### C_Traits.ResetTreeByCurrency
```lua
C_Traits.ResetTreeByCurrency(configID: number, treeID: number, traitCurrencyID: number) -> success: bool
```
Flags: secret args only when untainted

#### C_Traits.RollbackConfig
```lua
C_Traits.RollbackConfig(configID: number) -> success: bool
```
Flags: secret args only when untainted

#### C_Traits.SetSelection
```lua
C_Traits.SetSelection(configID: number, nodeID: number, nodeEntryID: number?, clearEdges: bool?) -> success: bool
```
Flags: secret args only when untainted

#### C_Traits.StageConfig
```lua
C_Traits.StageConfig(configID: number) -> success: bool
```
Flags: secret args only when untainted

#### C_Traits.TalentTestUnlearnSpells
```lua
C_Traits.TalentTestUnlearnSpells()
```

#### C_Traits.TryPurchaseAllRanks
```lua
C_Traits.TryPurchaseAllRanks(configID: number, nodeID: number) -> success: bool
```
Flags: secret args only when untainted

#### C_Traits.TryPurchaseToNode
```lua
C_Traits.TryPurchaseToNode(configID: number, nodeID: number) -> success: bool
```
Flags: secret args only when untainted

#### C_Traits.TryRefundToNode
```lua
C_Traits.TryRefundToNode(configID: number, nodeID: number, entryID: number) -> success: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `CONFIG_COMMIT_FAILED` | configID | ✅ | ✅ |  |
| `TRAIT_COND_INFO_CHANGED` | condID | ✅ | ✅ |  |
| `TRAIT_CONFIG_CREATED` | configInfo | ✅ | ✅ |  |
| `TRAIT_CONFIG_DELETED` | configID | ✅ | ✅ |  |
| `TRAIT_CONFIG_LIST_UPDATED` |  | ✅ | ✅ |  |
| `TRAIT_CONFIG_UPDATED` | configID | ✅ | ✅ |  |
| `TRAIT_NODE_CHANGED` | nodeID | ✅ | ✅ |  |
| `TRAIT_NODE_CHANGED_PARTIAL` | ID, info | ✅ | ✅ |  |
| `TRAIT_NODE_ENTRY_UPDATED` | nodeEntryID | ✅ | ✅ |  |
| `TRAIT_SUB_TREE_CHANGED` | subTreeID | ✅ | ✅ |  |
| `TRAIT_SYSTEM_INTERACTION_STARTED` | treeID | ✅ | ✅ |  |
| `TRAIT_SYSTEM_NPC_CLOSED` |  | ✅ | ✅ |  |
| `TRAIT_TREE_CHANGED` | treeID | ✅ | ✅ |  |
| `TRAIT_TREE_CURRENCY_INFO_UPDATED` | treeID | ✅ | ✅ |  |
| `TRY_PURCHASE_TO_NODE_PARTIAL_SUCCESS` | nodeFinishedOn | ✅ | ✅ |  |

## Tables (enums and structures)

### GroupCurrencyInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `traitNodeGroupID` | number |  |
| `currencyInfos` | TreeCurrencyInfo[] |  |

### IncreasedTraitData (Structure)
| Field | Type | Notes |
|---|---|---|
| `itemNameIncreasing` | string |  |
| `itemQualityIncreasing` | ItemQuality |  |
| `numPointsIncreased` | number |  |

### TraitCondInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `condID` | number |  |
| `ranksGranted` | number? |  |
| `isAlwaysMet` | bool |  |
| `isMet` | bool | True if the source for the condition has been fulfilled. |
| `isGate` | bool |  |
| `isSufficient` | bool | True if meeting the requirements for the condition means any nodes using this condition are considered fulfilled if the condition is met. |
| `type` | number | The value from the TraitConditionType enum the condition uses. |
| `questID` | number? |  |
| `achievementID` | number? |  |
| `specSetID` | number? |  |
| `playerLevel` | number? |  |
| `traitCurrencyID` | number? |  |
| `spentAmountRequired` | number? |  |
| `tooltipFormat` | string? |  |
| `traitCondAccountElementID` | number? |  |

### TraitConfigInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `type` | TraitConfigType |  |
| `name` | string |  |
| `treeIDs` | number[] |  |
| `usesSharedActionBars` | bool |  |

### TraitCurrencyCost (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `amount` | number |  |

### TraitDefinitionInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `spellID` | number? |  |
| `overrideName` | string? |  |
| `overrideSubtext` | string? |  |
| `overrideDescription` | string? |  |
| `overrideIcon` | number? |  |
| `overriddenSpellID` | number? |  |
| `subType` | TraitDefinitionSubType? |  |

### TraitEntryInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `definitionID` | number? | Nil on SubTreeSelection Node Entries |
| `subTreeID` | number? | Populated only on SubTreeSelection Node Entries; This is the SubTree that is activated if this Entry is chosen |
| `type` | TraitNodeEntryType |  |
| `maxRanks` | number |  |
| `isAvailable` | bool |  |
| `isDisplayError` | bool | True if this entry fails the TRAIT_CONDITION_TYPE_DISPLAY_ERROR condition check. Used to communicate a problem with the node to the player (e.g. A prerequisite node has not been purchased.) but will not prevent the player from spending points on the node. |
| `conditionIDs` | number[] |  |

### TraitEntryRankInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `entryID` | number |  |
| `rank` | number |  |

### TraitGateInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `topLeftNodeID` | number |  |
| `conditionID` | number |  |

### TraitGroupDisplayInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `groupID` | number |  |
| `treeID` | number |  |
| `skillLineID` | number |  |
| `orderIndex` | number |  |
| `displayName` | cstring |  |
| `icon` | number |  |

### TraitNodeInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `posX` | number |  |
| `posY` | number |  |
| `flags` | number |  |
| `entryIDs` | number[] |  |
| `entryIDsWithCommittedRanks` | number[] |  |
| `canPurchaseRank` | bool |  |
| `canRefundRank` | bool |  |
| `isAvailable` | bool |  |
| `isVisible` | bool |  |
| `isDisplayError` | bool | True if this node fails the TRAIT_CONDITION_TYPE_DISPLAY_ERROR condition check. Used to communicate a problem with the node to the player (e.g. A prerequisite node has not been purchased.) but will not prevent the player from spending points on the node. |
| `ranksPurchased` | number |  |
| `ranksIncreased` | number |  |
| `entryIDToRanksIncreased` | LuaValueVariant | A map of the entry IDs on this node to the number of ranks increased. This covers all entries on the node, which is important in the case of selection nodes where we have more than one option that could be increased. |
| `activeRank` | number |  |
| `currentRank` | number |  |
| `activeEntry` | TraitEntryRankInfo? |  |
| `nextEntry` | TraitEntryRankInfo? |  |
| `maxRanks` | number |  |
| `totalMaxRanks` | number |  |
| `type` | TraitNodeType |  |
| `visibleEdges` | TraitOutEdgeInfo[] |  |
| `meetsEdgeRequirements` | bool |  |
| `groupIDs` | number[] |  |
| `conditionIDs` | number[] |  |
| `isCascadeRepurchasable` | bool |  |
| `cascadeRepurchaseEntryID` | number? |  |
| `subTreeID` | number? | The SubTree this Node belongs to; Nil if it is not part of a SubTree |
| `subTreeActive` | bool? | True if this node has a SubTreeID, and the SubTree is chosen or staged; May be nil if not part of a SubTree at all |

### TraitNodeInfoPartial (Structure)
| Field | Type | Notes |
|---|---|---|
| `canPurchaseRank` | bool? |  |
| `canRefundRank` | bool? |  |
| `isAvailable` | bool? |  |
| `isVisible` | bool? |  |
| `ranksPurchased` | number? |  |
| `activeRank` | number? |  |
| `currentRank` | number? |  |
| `meetsEdgeRequirements` | bool? |  |
| `isCascadeRepurchasable` | bool? |  |
| `activeEntryID` | number? |  |
| `subTreeActive` | bool? |  |

### TraitOutEdgeInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `targetNode` | number |  |
| `type` | number |  |
| `visualStyle` | number |  |
| `isActive` | bool |  |

### TraitSubTreeInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `name` | string? |  |
| `description` | string? |  |
| `iconElementID` | textureAtlas? |  |
| `traitCurrencyID` | number? |  |
| `isActive` | bool |  |
| `subTreeSelectionNodeIDs` | number[] | SubTreeSelectionNodes whose choice entries include this SubTree |
| `posX` | number | Center X node position calculated from the posX values of all of this subTree's nodes |
| `posY` | number | Topmost Y node position taken from the posY values of all of this subTree's nodes |

### TraitTreeInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `gates` | TraitGateInfo[] |  |
| `hideSingleRankNumbers` | bool |  |
| `cannotRefund` | bool |  |
| `rootNodeID` | number? |  |
| `uiTextureKit` | textureKit |  |
| `titleText` | string? |  |

### TreeCurrencyInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `traitCurrencyID` | number |  |
| `quantity` | number |  |
| `maxQuantity` | number? |  |
| `spent` | number |  |
| `spentInTree` | number? |  |

