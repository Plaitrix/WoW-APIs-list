# LegendaryCrafting (`C_LegendaryCrafting`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_LegendaryCrafting.CloseRuneforgeInteraction()` |  | ✅ | ✅ |  |
| `C_LegendaryCrafting.CraftRuneforgeLegendary(description)` |  | ✅ | ✅ |  |
| `C_LegendaryCrafting.GetRuneforgeItemPreviewInfo(baseItem, [runeforgePowerID], [modifiers])` | info | ✅ | ✅ |  |
| `C_LegendaryCrafting.GetRuneforgeLegendaryComponentInfo(runeforgeLegendary)` | componentInfo | ✅ | ✅ |  |
| `C_LegendaryCrafting.GetRuneforgeLegendaryCost(baseItem)` | cost | ✅ | ✅ |  |
| `C_LegendaryCrafting.GetRuneforgeLegendaryCraftSpellID()` | spellID | ✅ | ✅ |  |
| `C_LegendaryCrafting.GetRuneforgeLegendaryCurrencies()` | currencies | ✅ | ✅ |  |
| `C_LegendaryCrafting.GetRuneforgeLegendaryUpgradeCost(runeforgeLegendary, upgradeItem)` | cost | ✅ | ✅ |  |
| `C_LegendaryCrafting.GetRuneforgeModifierInfo(baseItem, [powerID], addedModifierIndex, modifiers)` | name, description | ✅ | ✅ |  |
| `C_LegendaryCrafting.GetRuneforgeModifiers()` | modifiedReagentItemIDs | ✅ | ✅ |  |
| `C_LegendaryCrafting.GetRuneforgePowerInfo(runeforgePowerID)` | power | ✅ | ✅ |  |
| `C_LegendaryCrafting.GetRuneforgePowerSlots(runeforgePowerID)` | slotNames | ✅ | ✅ |  |
| `C_LegendaryCrafting.GetRuneforgePowers([baseItem], [filter])` | primaryRuneforgePowerIDs, otherRuneforgePowerIDs | ✅ | ✅ |  |
| `C_LegendaryCrafting.GetRuneforgePowersByClassSpecAndCovenant([classID], [specID], [covenantID], [filter])` | runeforgePowerIDs | ✅ | ✅ |  |
| `C_LegendaryCrafting.IsRuneforgeLegendary(item)` | isRuneforgeLegendary | ✅ | ✅ |  |
| `C_LegendaryCrafting.IsRuneforgeLegendaryMaxLevel(runeforgeLegendary)` | isMaxLevel | ✅ | ✅ |  |
| `C_LegendaryCrafting.IsUpgradeItemValidForRuneforgeLegendary(runeforgeLegendary, upgradeItem)` | isValid | ✅ | ✅ |  |
| `C_LegendaryCrafting.IsValidRuneforgeBaseItem(baseItem)` | isValid | ✅ | ✅ |  |
| `C_LegendaryCrafting.MakeRuneforgeCraftDescription(baseItem, runeforgePowerID, modifiers)` | description | ✅ | ✅ |  |
| `C_LegendaryCrafting.UpgradeRuneforgeLegendary(runeforgeLegendary, upgradeItem)` |  | ✅ | ✅ |  |

### Signatures

#### C_LegendaryCrafting.CloseRuneforgeInteraction
```lua
C_LegendaryCrafting.CloseRuneforgeInteraction()
```

#### C_LegendaryCrafting.CraftRuneforgeLegendary
```lua
C_LegendaryCrafting.CraftRuneforgeLegendary(description: RuneforgeLegendaryCraftDescription)
```
Flags: secret args only when untainted

#### C_LegendaryCrafting.GetRuneforgeItemPreviewInfo
```lua
C_LegendaryCrafting.GetRuneforgeItemPreviewInfo(baseItem: ItemLocationMixin, runeforgePowerID: number?, modifiers: number[]?) -> info: RuneforgeItemPreviewInfo?
```
Flags: secret args only when untainted

#### C_LegendaryCrafting.GetRuneforgeLegendaryComponentInfo
```lua
C_LegendaryCrafting.GetRuneforgeLegendaryComponentInfo(runeforgeLegendary: ItemLocationMixin) -> componentInfo: RuneforgeLegendaryComponentInfo
```
Flags: secret args only when untainted

#### C_LegendaryCrafting.GetRuneforgeLegendaryCost
```lua
C_LegendaryCrafting.GetRuneforgeLegendaryCost(baseItem: ItemLocationMixin) -> cost: CurrencyCost[]
```
Flags: secret args only when untainted

#### C_LegendaryCrafting.GetRuneforgeLegendaryCraftSpellID
```lua
C_LegendaryCrafting.GetRuneforgeLegendaryCraftSpellID() -> spellID: number
```

#### C_LegendaryCrafting.GetRuneforgeLegendaryCurrencies
```lua
C_LegendaryCrafting.GetRuneforgeLegendaryCurrencies() -> currencies: number[]
```

#### C_LegendaryCrafting.GetRuneforgeLegendaryUpgradeCost
```lua
C_LegendaryCrafting.GetRuneforgeLegendaryUpgradeCost(runeforgeLegendary: ItemLocationMixin, upgradeItem: ItemLocationMixin) -> cost: CurrencyCost[]
```
Flags: secret args only when untainted

#### C_LegendaryCrafting.GetRuneforgeModifierInfo
```lua
C_LegendaryCrafting.GetRuneforgeModifierInfo(baseItem: ItemLocationMixin, powerID: number?, addedModifierIndex: luaIndex, modifiers: number[]) -> name: string, description: string[]
```
Flags: secret args only when untainted

#### C_LegendaryCrafting.GetRuneforgeModifiers
```lua
C_LegendaryCrafting.GetRuneforgeModifiers() -> modifiedReagentItemIDs: number[]
```

#### C_LegendaryCrafting.GetRuneforgePowerInfo
```lua
C_LegendaryCrafting.GetRuneforgePowerInfo(runeforgePowerID: number) -> power: RuneforgePower
```
Flags: secret args only when untainted

#### C_LegendaryCrafting.GetRuneforgePowerSlots
```lua
C_LegendaryCrafting.GetRuneforgePowerSlots(runeforgePowerID: number) -> slotNames: cstring[]
```
Flags: secret args only when untainted

#### C_LegendaryCrafting.GetRuneforgePowers
```lua
C_LegendaryCrafting.GetRuneforgePowers(baseItem: ItemLocationMixin?, filter: RuneforgePowerFilter?) -> primaryRuneforgePowerIDs: number[], otherRuneforgePowerIDs: number[]
```
Flags: secret args only when untainted

#### C_LegendaryCrafting.GetRuneforgePowersByClassSpecAndCovenant
```lua
C_LegendaryCrafting.GetRuneforgePowersByClassSpecAndCovenant(classID: number?, specID: number?, covenantID: number?, filter: RuneforgePowerFilter?) -> runeforgePowerIDs: number[]
```
Flags: secret args only when untainted

#### C_LegendaryCrafting.IsRuneforgeLegendary
```lua
C_LegendaryCrafting.IsRuneforgeLegendary(item: ItemLocationMixin) -> isRuneforgeLegendary: bool
```
Flags: secret args only when untainted

#### C_LegendaryCrafting.IsRuneforgeLegendaryMaxLevel
```lua
C_LegendaryCrafting.IsRuneforgeLegendaryMaxLevel(runeforgeLegendary: ItemLocationMixin) -> isMaxLevel: bool
```
Flags: secret args only when untainted

#### C_LegendaryCrafting.IsUpgradeItemValidForRuneforgeLegendary
```lua
C_LegendaryCrafting.IsUpgradeItemValidForRuneforgeLegendary(runeforgeLegendary: ItemLocationMixin, upgradeItem: ItemLocationMixin) -> isValid: bool
```
Flags: secret args only when untainted

#### C_LegendaryCrafting.IsValidRuneforgeBaseItem
```lua
C_LegendaryCrafting.IsValidRuneforgeBaseItem(baseItem: ItemLocationMixin) -> isValid: bool
```
Flags: secret args only when untainted

#### C_LegendaryCrafting.MakeRuneforgeCraftDescription
```lua
C_LegendaryCrafting.MakeRuneforgeCraftDescription(baseItem: ItemLocationMixin, runeforgePowerID: number, modifiers: number[]) -> description: RuneforgeLegendaryCraftDescription
```
Flags: secret args only when untainted

#### C_LegendaryCrafting.UpgradeRuneforgeLegendary
```lua
C_LegendaryCrafting.UpgradeRuneforgeLegendary(runeforgeLegendary: ItemLocationMixin, upgradeItem: ItemLocationMixin)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `NEW_RUNEFORGE_POWER_ADDED` | powerID | ✅ | ✅ |  |
| `RUNEFORGE_LEGENDARY_CRAFTING_CLOSED` |  | ✅ | ✅ |  |
| `RUNEFORGE_LEGENDARY_CRAFTING_OPENED` | isUpgrade | ✅ | ✅ |  |
| `RUNEFORGE_POWER_INFO_UPDATED` | powerID | ✅ | ✅ |  |

