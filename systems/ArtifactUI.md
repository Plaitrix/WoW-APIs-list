# ArtifactUI (`C_ArtifactUI`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ArtifactUI.AddPower(powerID)` | success | ✅ | ✅ |  |
| `C_ArtifactUI.ApplyCursorRelicToSlot(relicSlotIndex)` |  | ✅ | ✅ |  |
| `C_ArtifactUI.CanApplyArtifactRelic(relicItemID, onlyUnlocked)` | canApply | ✅ | ✅ |  |
| `C_ArtifactUI.CanApplyCursorRelicToSlot(relicSlotIndex)` | canApply | ✅ | ✅ |  |
| `C_ArtifactUI.CanApplyRelicItemIDToEquippedArtifactSlot(relicItemID, relicSlotIndex)` | canApply | ✅ | ✅ |  |
| `C_ArtifactUI.CanApplyRelicItemIDToSlot(relicItemID, relicSlotIndex)` | canApply | ✅ | ✅ |  |
| `C_ArtifactUI.CheckRespecNPC()` | canRespec | ✅ | ✅ |  |
| `C_ArtifactUI.Clear()` |  | ✅ | ✅ |  |
| `C_ArtifactUI.ClearForgeCamera()` |  | ✅ | ✅ |  |
| `C_ArtifactUI.ConfirmRespec()` |  | ✅ | ✅ |  |
| `C_ArtifactUI.DoesEquippedArtifactHaveAnyRelicsSlotted()` | hasAnyRelicsSlotted | ✅ | ✅ |  |
| `C_ArtifactUI.GetAppearanceInfo(appearanceSetIndex, appearanceIndex)` | artifactAppearanceID, appearanceName, displayIndex, unlocked, failureDescription, uiCameraID, altHandCameraID, swatchColorR, swatchColorG, swatchColorB, modelOpacity, modelSaturation, obtainable | ✅ | ✅ |  |
| `C_ArtifactUI.GetAppearanceInfoByID(artifactAppearanceID)` | artifactAppearanceSetID, artifactAppearanceID, appearanceName, displayIndex, unlocked, failureDescription, uiCameraID, altHandCameraID, swatchColorR, swatchColorG, swatchColorB, modelOpacity, modelSaturation, obtainable | ✅ | ✅ |  |
| `C_ArtifactUI.GetAppearanceSetInfo(appearanceSetIndex)` | artifactAppearanceSetID, appearanceSetName, appearanceSetDescription, numAppearances | ✅ | ✅ |  |
| `C_ArtifactUI.GetArtifactArtInfo()` | artifactArtInfo | ✅ | ✅ |  |
| `C_ArtifactUI.GetArtifactInfo()` | itemID, altItemID, name, icon, xp, pointsSpent, quality, artifactAppearanceID, appearanceModID, itemAppearanceID, altItemAppearanceID, altOnTop, tier | ✅ | ✅ |  |
| `C_ArtifactUI.GetArtifactItemID()` | itemID | ✅ | ✅ |  |
| `C_ArtifactUI.GetArtifactTier()` | tier | ✅ | ✅ |  |
| `C_ArtifactUI.GetArtifactXPRewardTargetInfo(artifactCategoryID)` | name, icon | ✅ | ✅ |  |
| `C_ArtifactUI.GetCostForPointAtRank(rank, tier)` | cost | ✅ | ✅ |  |
| `C_ArtifactUI.GetEquippedArtifactArtInfo()` | artifactArtInfo | ✅ | ✅ |  |
| `C_ArtifactUI.GetEquippedArtifactInfo()` | itemID, altItemID, name, icon, xp, pointsSpent, quality, artifactAppearanceID, appearanceModID, itemAppearanceID, altItemAppearanceID, altOnTop, tier | ✅ | ✅ |  |
| `C_ArtifactUI.GetEquippedArtifactItemID()` | itemID | ✅ | ✅ |  |
| `C_ArtifactUI.GetEquippedArtifactNumRelicSlots(onlyUnlocked)` | numRelicSlots | ✅ | ✅ |  |
| `C_ArtifactUI.GetEquippedArtifactRelicInfo(relicSlotIndex)` | name, icon, slotTypeName, link | ✅ | ✅ |  |
| `C_ArtifactUI.GetEquippedRelicLockedReason(relicSlotIndex)` | lockedReason | ✅ | ✅ |  |
| `C_ArtifactUI.GetForgeRotation()` | forgeRotationX, forgeRotationY, forgeRotationZ | ✅ | ✅ |  |
| `C_ArtifactUI.GetItemLevelIncreaseProvidedByRelic(itemLinkOrID)` | itemIevelIncrease | ✅ | ✅ |  |
| `C_ArtifactUI.GetMetaPowerInfo()` | spellID, powerCost, currentRank | ✅ | ✅ |  |
| `C_ArtifactUI.GetNumAppearanceSets()` | numAppearanceSets | ✅ | ✅ |  |
| `C_ArtifactUI.GetNumObtainedArtifacts()` | numObtainedArtifacts | ✅ | ✅ |  |
| `C_ArtifactUI.GetNumRelicSlots(onlyUnlocked)` | numRelicSlots | ✅ | ✅ |  |
| `C_ArtifactUI.GetPointsRemaining()` | pointsRemaining | ✅ | ✅ |  |
| `C_ArtifactUI.GetPowerHyperlink(powerID)` | link | ✅ | ✅ |  |
| `C_ArtifactUI.GetPowerInfo(powerID)` | powerInfo | ✅ | ✅ |  |
| `C_ArtifactUI.GetPowerLinks(powerID)` | linkingPowerID | ✅ | ✅ |  |
| `C_ArtifactUI.GetPowers()` | powerID | ✅ | ✅ |  |
| `C_ArtifactUI.GetPowersAffectedByRelic(relicSlotIndex)` | powerIDs | ✅ | ✅ |  |
| `C_ArtifactUI.GetPowersAffectedByRelicItemLink(relicItemInfo)` | powerIDs | ✅ | ✅ |  |
| `C_ArtifactUI.GetPreviewAppearance()` | artifactAppearanceID | ✅ | ✅ |  |
| `C_ArtifactUI.GetRelicInfo(relicSlotIndex)` | name, icon, slotTypeName, link | ✅ | ✅ |  |
| `C_ArtifactUI.GetRelicInfoByItemID(itemID)` | name, icon, slotTypeName, link | ✅ | ✅ |  |
| `C_ArtifactUI.GetRelicLockedReason(relicSlotIndex)` | lockedReason | ✅ | ✅ |  |
| `C_ArtifactUI.GetRelicSlotType(relicSlotIndex)` | slotTypeName | ✅ | ✅ |  |
| `C_ArtifactUI.GetRespecArtifactArtInfo()` | artifactArtInfo | ✅ | ✅ |  |
| `C_ArtifactUI.GetRespecArtifactInfo()` | itemID, altItemID, name, icon, xp, pointsSpent, quality, artifactAppearanceID, appearanceModID, itemAppearanceID, altItemAppearanceID, altOnTop, tier | ✅ | ✅ |  |
| `C_ArtifactUI.GetRespecCost()` | cost | ✅ | ✅ |  |
| `C_ArtifactUI.GetTotalPowerCost(startingTrait, numTraits, artifactTier)` | totalArtifactPowerCost | ✅ | ✅ |  |
| `C_ArtifactUI.GetTotalPurchasedRanks()` | totalPurchasedRanks | ✅ | ✅ |  |
| `C_ArtifactUI.IsArtifactDisabled()` | artifactDisabled | ✅ | ✅ |  |
| `C_ArtifactUI.IsArtifactItem(itemLocation)` | isArtifact | ✅ | ✅ |  |
| `C_ArtifactUI.IsAtForge()` | isAtForge | ✅ | ✅ |  |
| `C_ArtifactUI.IsEquippedArtifactDisabled()` | artifactDisabled | ✅ | ✅ |  |
| `C_ArtifactUI.IsEquippedArtifactMaxed()` | artifactMaxed | ✅ | ✅ |  |
| `C_ArtifactUI.IsMaxedByRulesOrEffect()` | isEffectivelyMaxed | ✅ | ✅ |  |
| `C_ArtifactUI.IsPowerKnown(powerID)` | known | ✅ | ✅ |  |
| `C_ArtifactUI.IsViewedArtifactEquipped()` | isViewedArtifactEquipped | ✅ | ✅ |  |
| `C_ArtifactUI.SetAppearance(artifactAppearanceID)` |  | ✅ | ✅ |  |
| `C_ArtifactUI.SetForgeCamera()` |  | ✅ | ✅ |  |
| `C_ArtifactUI.SetForgeRotation(forgeRotationX, forgeRotationY, forgeRotationZ)` |  | ✅ | ✅ |  |
| `C_ArtifactUI.SetPreviewAppearance(artifactAppearanceID)` |  | ✅ | ✅ |  |
| `C_ArtifactUI.ShouldSuppressForgeRotation()` | shouldSuppressForgeRotation | ✅ | ✅ |  |

### Signatures

#### C_ArtifactUI.AddPower
```lua
C_ArtifactUI.AddPower(powerID: number) -> success: bool
```
Flags: secret args only when untainted

#### C_ArtifactUI.ApplyCursorRelicToSlot
```lua
C_ArtifactUI.ApplyCursorRelicToSlot(relicSlotIndex: luaIndex)
```
Flags: secret args only when untainted

#### C_ArtifactUI.CanApplyArtifactRelic
```lua
C_ArtifactUI.CanApplyArtifactRelic(relicItemID: number, onlyUnlocked: bool) -> canApply: bool
```
Flags: secret args only when untainted

#### C_ArtifactUI.CanApplyCursorRelicToSlot
```lua
C_ArtifactUI.CanApplyCursorRelicToSlot(relicSlotIndex: luaIndex) -> canApply: bool
```
Flags: secret args only when untainted

#### C_ArtifactUI.CanApplyRelicItemIDToEquippedArtifactSlot
```lua
C_ArtifactUI.CanApplyRelicItemIDToEquippedArtifactSlot(relicItemID: number, relicSlotIndex: luaIndex) -> canApply: bool
```
Flags: secret args only when untainted

#### C_ArtifactUI.CanApplyRelicItemIDToSlot
```lua
C_ArtifactUI.CanApplyRelicItemIDToSlot(relicItemID: number, relicSlotIndex: luaIndex) -> canApply: bool
```
Flags: secret args only when untainted

#### C_ArtifactUI.CheckRespecNPC
```lua
C_ArtifactUI.CheckRespecNPC() -> canRespec: bool
```

#### C_ArtifactUI.Clear
```lua
C_ArtifactUI.Clear()
```

#### C_ArtifactUI.ClearForgeCamera
```lua
C_ArtifactUI.ClearForgeCamera()
```

#### C_ArtifactUI.ConfirmRespec
```lua
C_ArtifactUI.ConfirmRespec()
```

#### C_ArtifactUI.DoesEquippedArtifactHaveAnyRelicsSlotted
```lua
C_ArtifactUI.DoesEquippedArtifactHaveAnyRelicsSlotted() -> hasAnyRelicsSlotted: bool
```

#### C_ArtifactUI.GetAppearanceInfo
```lua
C_ArtifactUI.GetAppearanceInfo(appearanceSetIndex: number, appearanceIndex: number) -> artifactAppearanceID: number, appearanceName: string, displayIndex: number, unlocked: bool, failureDescription: string?, uiCameraID: number, altHandCameraID: number?, swatchColorR: number, swatchColorG: number, swatchColorB: number, modelOpacity: number, modelSaturation: number, obtainable: bool
```
Flags: secret args only when untainted

#### C_ArtifactUI.GetAppearanceInfoByID
```lua
C_ArtifactUI.GetAppearanceInfoByID(artifactAppearanceID: number) -> artifactAppearanceSetID: number, artifactAppearanceID: number, appearanceName: string, displayIndex: number, unlocked: bool, failureDescription: string?, uiCameraID: number, altHandCameraID: number?, swatchColorR: number, swatchColorG: number, swatchColorB: number, modelOpacity: number, modelSaturation: number, obtainable: bool
```
Flags: secret args only when untainted

#### C_ArtifactUI.GetAppearanceSetInfo
```lua
C_ArtifactUI.GetAppearanceSetInfo(appearanceSetIndex: number) -> artifactAppearanceSetID: number, appearanceSetName: string, appearanceSetDescription: string, numAppearances: number
```
Flags: secret args only when untainted

#### C_ArtifactUI.GetArtifactArtInfo
```lua
C_ArtifactUI.GetArtifactArtInfo() -> artifactArtInfo: ArtifactArtInfo
```

#### C_ArtifactUI.GetArtifactInfo
```lua
C_ArtifactUI.GetArtifactInfo() -> itemID: number, altItemID: number?, name: string, icon: fileID, xp: number, pointsSpent: number, quality: number, artifactAppearanceID: number, appearanceModID: number, itemAppearanceID: number?, altItemAppearanceID: number?, altOnTop: bool, tier: ArtifactTiers
```

#### C_ArtifactUI.GetArtifactItemID
```lua
C_ArtifactUI.GetArtifactItemID() -> itemID: number
```

#### C_ArtifactUI.GetArtifactTier
```lua
C_ArtifactUI.GetArtifactTier() -> tier: ArtifactTiers?
```

#### C_ArtifactUI.GetArtifactXPRewardTargetInfo
```lua
C_ArtifactUI.GetArtifactXPRewardTargetInfo(artifactCategoryID: number) -> name: string, icon: fileID
```
Flags: secret args only when untainted

#### C_ArtifactUI.GetCostForPointAtRank
```lua
C_ArtifactUI.GetCostForPointAtRank(rank: number, tier: ArtifactTiers) -> cost: number
```
Flags: secret args only when untainted

#### C_ArtifactUI.GetEquippedArtifactArtInfo
```lua
C_ArtifactUI.GetEquippedArtifactArtInfo() -> artifactArtInfo: ArtifactArtInfo
```

#### C_ArtifactUI.GetEquippedArtifactInfo
```lua
C_ArtifactUI.GetEquippedArtifactInfo() -> itemID: number, altItemID: number?, name: string, icon: fileID, xp: number, pointsSpent: number, quality: number, artifactAppearanceID: number, appearanceModID: number, itemAppearanceID: number?, altItemAppearanceID: number?, altOnTop: bool, tier: ArtifactTiers
```

#### C_ArtifactUI.GetEquippedArtifactItemID
```lua
C_ArtifactUI.GetEquippedArtifactItemID() -> itemID: number
```

#### C_ArtifactUI.GetEquippedArtifactNumRelicSlots
```lua
C_ArtifactUI.GetEquippedArtifactNumRelicSlots(onlyUnlocked: bool) -> numRelicSlots: number
```
Flags: secret args only when untainted

#### C_ArtifactUI.GetEquippedArtifactRelicInfo
```lua
C_ArtifactUI.GetEquippedArtifactRelicInfo(relicSlotIndex: luaIndex) -> name: string, icon: fileID, slotTypeName: cstring, link: string
```
Flags: secret args only when untainted

#### C_ArtifactUI.GetEquippedRelicLockedReason
```lua
C_ArtifactUI.GetEquippedRelicLockedReason(relicSlotIndex: luaIndex) -> lockedReason: string?
```
Flags: secret args only when untainted

#### C_ArtifactUI.GetForgeRotation
```lua
C_ArtifactUI.GetForgeRotation() -> forgeRotationX: number, forgeRotationY: number, forgeRotationZ: number
```

#### C_ArtifactUI.GetItemLevelIncreaseProvidedByRelic
```lua
C_ArtifactUI.GetItemLevelIncreaseProvidedByRelic(itemLinkOrID: ItemInfo) -> itemIevelIncrease: number
```
Flags: secret args only when untainted

#### C_ArtifactUI.GetMetaPowerInfo
```lua
C_ArtifactUI.GetMetaPowerInfo() -> spellID: number, powerCost: number, currentRank: number
```

#### C_ArtifactUI.GetNumAppearanceSets
```lua
C_ArtifactUI.GetNumAppearanceSets() -> numAppearanceSets: number
```

#### C_ArtifactUI.GetNumObtainedArtifacts
```lua
C_ArtifactUI.GetNumObtainedArtifacts() -> numObtainedArtifacts: number
```

#### C_ArtifactUI.GetNumRelicSlots
```lua
C_ArtifactUI.GetNumRelicSlots(onlyUnlocked: bool) -> numRelicSlots: number
```
Flags: secret args only when untainted

#### C_ArtifactUI.GetPointsRemaining
```lua
C_ArtifactUI.GetPointsRemaining() -> pointsRemaining: number
```

#### C_ArtifactUI.GetPowerHyperlink
```lua
C_ArtifactUI.GetPowerHyperlink(powerID: number) -> link: cstring
```
Flags: secret args only when untainted

#### C_ArtifactUI.GetPowerInfo
```lua
C_ArtifactUI.GetPowerInfo(powerID: number) -> powerInfo: ArtifactPowerInfo
```
Flags: secret args only when untainted

#### C_ArtifactUI.GetPowerLinks
```lua
C_ArtifactUI.GetPowerLinks(powerID: number) -> linkingPowerID: number[]
```
Flags: secret args only when untainted

#### C_ArtifactUI.GetPowers
```lua
C_ArtifactUI.GetPowers() -> powerID: number[]
```

#### C_ArtifactUI.GetPowersAffectedByRelic
```lua
C_ArtifactUI.GetPowersAffectedByRelic(relicSlotIndex: luaIndex) -> powerIDs: number
```
Flags: secret args only when untainted

#### C_ArtifactUI.GetPowersAffectedByRelicItemLink
```lua
C_ArtifactUI.GetPowersAffectedByRelicItemLink(relicItemInfo: ItemInfo) -> powerIDs: number
```
Flags: secret args only when untainted

#### C_ArtifactUI.GetPreviewAppearance
```lua
C_ArtifactUI.GetPreviewAppearance() -> artifactAppearanceID: number?
```

#### C_ArtifactUI.GetRelicInfo
```lua
C_ArtifactUI.GetRelicInfo(relicSlotIndex: luaIndex) -> name: string, icon: fileID, slotTypeName: cstring, link: string
```
Flags: secret args only when untainted

#### C_ArtifactUI.GetRelicInfoByItemID
```lua
C_ArtifactUI.GetRelicInfoByItemID(itemID: number) -> name: string, icon: fileID, slotTypeName: cstring, link: string
```
Flags: secret args only when untainted

#### C_ArtifactUI.GetRelicLockedReason
```lua
C_ArtifactUI.GetRelicLockedReason(relicSlotIndex: luaIndex) -> lockedReason: string?
```
Flags: secret args only when untainted

#### C_ArtifactUI.GetRelicSlotType
```lua
C_ArtifactUI.GetRelicSlotType(relicSlotIndex: luaIndex) -> slotTypeName: cstring
```
Flags: secret args only when untainted

#### C_ArtifactUI.GetRespecArtifactArtInfo
```lua
C_ArtifactUI.GetRespecArtifactArtInfo() -> artifactArtInfo: ArtifactArtInfo
```

#### C_ArtifactUI.GetRespecArtifactInfo
```lua
C_ArtifactUI.GetRespecArtifactInfo() -> itemID: number, altItemID: number?, name: string, icon: fileID, xp: number, pointsSpent: number, quality: number, artifactAppearanceID: number, appearanceModID: number, itemAppearanceID: number?, altItemAppearanceID: number?, altOnTop: bool, tier: ArtifactTiers
```

#### C_ArtifactUI.GetRespecCost
```lua
C_ArtifactUI.GetRespecCost() -> cost: number
```

#### C_ArtifactUI.GetTotalPowerCost
```lua
C_ArtifactUI.GetTotalPowerCost(startingTrait: luaIndex, numTraits: number, artifactTier: ArtifactTiers) -> totalArtifactPowerCost: number
```
Flags: secret args only when untainted

#### C_ArtifactUI.GetTotalPurchasedRanks
```lua
C_ArtifactUI.GetTotalPurchasedRanks() -> totalPurchasedRanks: number
```

#### C_ArtifactUI.IsArtifactDisabled
```lua
C_ArtifactUI.IsArtifactDisabled() -> artifactDisabled: bool
```

#### C_ArtifactUI.IsArtifactItem
```lua
C_ArtifactUI.IsArtifactItem(itemLocation: ItemLocationMixin) -> isArtifact: bool
```
Flags: secret args only when untainted

#### C_ArtifactUI.IsAtForge
```lua
C_ArtifactUI.IsAtForge() -> isAtForge: bool
```

#### C_ArtifactUI.IsEquippedArtifactDisabled
```lua
C_ArtifactUI.IsEquippedArtifactDisabled() -> artifactDisabled: bool
```

#### C_ArtifactUI.IsEquippedArtifactMaxed
```lua
C_ArtifactUI.IsEquippedArtifactMaxed() -> artifactMaxed: bool
```

#### C_ArtifactUI.IsMaxedByRulesOrEffect
```lua
C_ArtifactUI.IsMaxedByRulesOrEffect() -> isEffectivelyMaxed: bool
```

#### C_ArtifactUI.IsPowerKnown
```lua
C_ArtifactUI.IsPowerKnown(powerID: number) -> known: bool
```
Flags: secret args only when untainted

#### C_ArtifactUI.IsViewedArtifactEquipped
```lua
C_ArtifactUI.IsViewedArtifactEquipped() -> isViewedArtifactEquipped: bool
```

#### C_ArtifactUI.SetAppearance
```lua
C_ArtifactUI.SetAppearance(artifactAppearanceID: number)
```
Flags: secret args only when untainted

#### C_ArtifactUI.SetForgeCamera
```lua
C_ArtifactUI.SetForgeCamera()
```

#### C_ArtifactUI.SetForgeRotation
```lua
C_ArtifactUI.SetForgeRotation(forgeRotationX: number, forgeRotationY: number, forgeRotationZ: number)
```
Flags: secret args only when untainted

#### C_ArtifactUI.SetPreviewAppearance
> Call without an argument to clear the preview.
```lua
C_ArtifactUI.SetPreviewAppearance(artifactAppearanceID: number)
```
Flags: secret args only when untainted

#### C_ArtifactUI.ShouldSuppressForgeRotation
```lua
C_ArtifactUI.ShouldSuppressForgeRotation() -> shouldSuppressForgeRotation: bool
```

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ARTIFACT_CLOSE` |  | ✅ | ✅ |  |
| `ARTIFACT_ENDGAME_REFUND` | numRefundedPowers, refundedTier, bagOrSlotIndex, slotIndex | ✅ | ✅ |  |
| `ARTIFACT_RELIC_FORGE_CLOSE` |  | ✅ | ✅ |  |
| `ARTIFACT_RELIC_FORGE_PREVIEW_RELIC_CHANGED` |  | ✅ | ✅ |  |
| `ARTIFACT_RELIC_FORGE_UPDATE` |  | ✅ | ✅ |  |
| `ARTIFACT_RELIC_INFO_RECEIVED` |  | ✅ | ✅ |  |
| `ARTIFACT_RESPEC_PROMPT` |  | ✅ | ✅ |  |
| `ARTIFACT_TIER_CHANGED` | newTier, bagOrSlotIndex, slotIndex | ✅ | ✅ |  |
| `ARTIFACT_UPDATE` | newItem | ✅ | ✅ |  |
| `ARTIFACT_XP_UPDATE` |  | ✅ | ✅ |  |

## Tables (enums and structures)

### ArtifactAppearanceInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `artifactAppearanceID` | number |  |
| `appearanceName` | string |  |
| `displayIndex` | number |  |
| `unlocked` | bool |  |
| `failureDescription` | string? |  |
| `uiCameraID` | number |  |
| `altHandCameraID` | number? |  |
| `swatchColor` | ColorMixin |  |
| `modelOpacity` | number |  |
| `modelSaturation` | number |  |
| `obtainable` | bool |  |

### ArtifactAppearanceSetInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `artifactAppearanceSetID` | number |  |
| `appearanceSetName` | string |  |
| `appearanceSetDescription` | string |  |
| `numAppearances` | number |  |

### ArtifactArtInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `textureKit` | textureKit |  |
| `titleName` | string |  |
| `titleColor` | ColorMixin |  |
| `barConnectedColor` | ColorMixin |  |
| `barDisconnectedColor` | ColorMixin |  |
| `uiModelSceneID` | number |  |
| `spellVisualKitID` | number |  |

### ArtifactInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `itemID` | number |  |
| `altItemID` | number? |  |
| `name` | string |  |
| `icon` | fileID |  |
| `xp` | number |  |
| `pointsSpent` | number |  |
| `quality` | number |  |
| `artifactAppearanceID` | number |  |
| `appearanceModID` | number |  |
| `itemAppearanceID` | number? |  |
| `altItemAppearanceID` | number? |  |
| `altOnTop` | bool |  |
| `tier` | ArtifactTiers |  |

### ArtifactMetaPowerInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `spellID` | number |  |
| `powerCost` | number |  |
| `currentRank` | number |  |

### ArtifactPowerInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `spellID` | number |  |
| `cost` | number |  |
| `currentRank` | number |  |
| `maxRank` | number |  |
| `bonusRanks` | number |  |
| `numMaxRankBonusFromTier` | number |  |
| `prereqsMet` | bool |  |
| `isStart` | bool |  |
| `isGoldMedal` | bool |  |
| `isFinal` | bool |  |
| `tier` | luaIndex |  |
| `position` | Vector2DMixin |  |
| `offset` | Vector2DMixin? |  |
| `linearIndex` | luaIndex? |  |

### ArtifactRelicInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `name` | string |  |
| `icon` | fileID |  |
| `slotTypeName` | cstring | Matches the socket identifiers used in the socketing system. |
| `link` | string |  |

