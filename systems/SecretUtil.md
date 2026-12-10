# SecretUtil (`C_Secrets`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Secrets.CanCompareUnitTokens(unit1, unit2)` | isUnitComparisonPermitted | ✅ | ✅ |  |
| `C_Secrets.GetPowerTypeSecrecy(powerType)` | secrecy | ✅ | ✅ |  |
| `C_Secrets.GetSpellAuraSecrecy(spellIdentifier)` | secrecy | ✅ | ✅ |  |
| `C_Secrets.GetSpellCastSecrecy(spellIdentifier)` | secrecy | ✅ | ✅ |  |
| `C_Secrets.GetSpellCooldownSecrecy(spellIdentifier)` | secrecy | ✅ | ✅ |  |
| `C_Secrets.HasSecretRestrictions()` | hasSecretRestrictions | ✅ | ✅ |  |
| `C_Secrets.ShouldActionCooldownBeSecret(actionID)` | isCooldownSecret | ✅ | ✅ |  |
| `C_Secrets.ShouldAurasBeSecret()` | hasSecretAuras | ✅ | ✅ |  |
| `C_Secrets.ShouldCooldownsBeSecret()` | hasSecretCooldowns | ✅ | ✅ |  |
| `C_Secrets.ShouldSpellAuraBeSecret(spellIdentifier)` | isAuraSecret | ✅ | ✅ |  |
| `C_Secrets.ShouldSpellBookItemCooldownBeSecret(spellBookItemSlotIndex, spellBookItemSpellBank)` | isCooldownSecret | ✅ | ✅ |  |
| `C_Secrets.ShouldSpellCooldownBeSecret(spellIdentifier)` | isCooldownSecret | ✅ | ✅ |  |
| `C_Secrets.ShouldTotemSlotBeSecret(slot)` | isTotemSecret | ✅ | ✅ |  |
| `C_Secrets.ShouldTotemSpellBeSecret(spellID)` | isTotemSecret | ✅ | ✅ |  |
| `C_Secrets.ShouldUnitAuraIndexBeSecret(unit, index, [filter])` | isAuraSecret | ✅ | ✅ |  |
| `C_Secrets.ShouldUnitAuraInstanceBeSecret(unit, auraInstanceID)` | isAuraSecret | ✅ | ✅ |  |
| `C_Secrets.ShouldUnitAuraSlotBeSecret(unit, slot)` | isAuraSecret | ✅ | ✅ |  |
| `C_Secrets.ShouldUnitComparisonBeSecret(unit1, unit2)` | isUnitComparisonSecret | ✅ | ✅ |  |
| `C_Secrets.ShouldUnitHealthMaxBeSecret(unit)` | isUnitHealthMaxSecret | ✅ | ✅ |  |
| `C_Secrets.ShouldUnitIdentityBeSecret(unit)` | isUnitIdentitySecret | ✅ | ✅ |  |
| `C_Secrets.ShouldUnitPowerBeSecret(unit, [powerType])` | isUnitPowerSecret | ✅ | ✅ |  |
| `C_Secrets.ShouldUnitPowerMaxBeSecret(unit, [powerType])` | isUnitPowerMaxSecret | ✅ | ✅ |  |
| `C_Secrets.ShouldUnitSpellCastBeSecret(unit, spellIdentifier)` | isSpellCastSecret | ✅ | ✅ |  |
| `C_Secrets.ShouldUnitSpellCastingBeSecret(unit)` | isSpellCastingSecret | ✅ | ✅ |  |
| `C_Secrets.ShouldUnitStatsBeSecret()` | hasSecretStats | ✅ | ✅ |  |
| `C_Secrets.ShouldUnitThreatStateBeSecret(unit, [mobUnit])` | isUnitThreatSecret | ✅ | ✅ |  |
| `C_Secrets.ShouldUnitThreatValuesBeSecret(unit, mobUnit)` | isUnitThreatSecret | ✅ | ✅ |  |

### Signatures

#### C_Secrets.CanCompareUnitTokens
> Returns true if queries to compare two input unit tokens are permitted. If this returns false, APIs guarded by the RequiresComparableUnitTokens predicate will fail.
```lua
C_Secrets.CanCompareUnitTokens(unit1: UnitToken, unit2: UnitToken) -> isUnitComparisonPermitted: bool
```
Flags: secret args only when untainted

#### C_Secrets.GetPowerTypeSecrecy
> Queries the base secrecy for a power type.
```lua
C_Secrets.GetPowerTypeSecrecy(powerType: PowerType) -> secrecy: SecrecyLevel
```
Flags: secret args only when untainted

#### C_Secrets.GetSpellAuraSecrecy
> Queries the base secrecy for a spell if queried as an aura.
```lua
C_Secrets.GetSpellAuraSecrecy(spellIdentifier: SpellIdentifier) -> secrecy: SecrecyLevel
```
Flags: secret args only when untainted

#### C_Secrets.GetSpellCastSecrecy
> Queries the base secrecy for a spell if queried as a cast.
```lua
C_Secrets.GetSpellCastSecrecy(spellIdentifier: SpellIdentifier) -> secrecy: SecrecyLevel
```
Flags: secret args only when untainted

#### C_Secrets.GetSpellCooldownSecrecy
> Queries the base secrecy for a spell if queried as a cooldown.
```lua
C_Secrets.GetSpellCooldownSecrecy(spellIdentifier: SpellIdentifier) -> secrecy: SecrecyLevel
```
Flags: secret args only when untainted

#### C_Secrets.HasSecretRestrictions
> Returns true if this client build has secret value restrictions enabled. If false, all APIs that are tagged as potentially returning secrets will never do so.
```lua
C_Secrets.HasSecretRestrictions() -> hasSecretRestrictions: bool
```

#### C_Secrets.ShouldActionCooldownBeSecret
> Returns true if a given action bar slot ID will produce secret values for cooldowns if queried.
```lua
C_Secrets.ShouldActionCooldownBeSecret(actionID: luaIndex) -> isCooldownSecret: bool
```
Flags: secret args only when untainted

#### C_Secrets.ShouldAurasBeSecret
> Returns true if queries for aura data will generally produce secret values.
```lua
C_Secrets.ShouldAurasBeSecret() -> hasSecretAuras: bool
```

#### C_Secrets.ShouldCooldownsBeSecret
> Returns true if queries for cooldown data will generally produce secret values.
```lua
C_Secrets.ShouldCooldownsBeSecret() -> hasSecretCooldowns: bool
```

#### C_Secrets.ShouldSpellAuraBeSecret
> Returns true if a given spell identifier would, if applied as an aura, produce secret values when queried.
```lua
C_Secrets.ShouldSpellAuraBeSecret(spellIdentifier: SpellIdentifier) -> isAuraSecret: bool
```
Flags: secret args only when untainted

#### C_Secrets.ShouldSpellBookItemCooldownBeSecret
> Returns true if a given spellbook item will produce secret values for cooldowns if queried.
```lua
C_Secrets.ShouldSpellBookItemCooldownBeSecret(spellBookItemSlotIndex: luaIndex, spellBookItemSpellBank: SpellBookSpellBank) -> isCooldownSecret: bool
```
Flags: secret args only when untainted

#### C_Secrets.ShouldSpellCooldownBeSecret
> Returns true if a given spell identifier will produce secret values for cooldowns if queried.
```lua
C_Secrets.ShouldSpellCooldownBeSecret(spellIdentifier: SpellIdentifier) -> isCooldownSecret: bool
```
Flags: secret args only when untainted

#### C_Secrets.ShouldTotemSlotBeSecret
> Returns true if information about a totem slot will produce secret values if queried.
```lua
C_Secrets.ShouldTotemSlotBeSecret(slot: luaIndex) -> isTotemSecret: bool
```
Flags: secret args only when untainted

#### C_Secrets.ShouldTotemSpellBeSecret
> Returns true if information about a spell when associated with a totem slot will produce secret values if queried.
```lua
C_Secrets.ShouldTotemSpellBeSecret(spellID: number) -> isTotemSecret: bool
```
Flags: secret args only when untainted

#### C_Secrets.ShouldUnitAuraIndexBeSecret
> Returns true if a given aura index will produce secret values if queried.
```lua
C_Secrets.ShouldUnitAuraIndexBeSecret(unit: UnitToken, index: luaIndex, filter: AuraFilters?) -> isAuraSecret: bool
```
Flags: secret args only when untainted

#### C_Secrets.ShouldUnitAuraInstanceBeSecret
> Returns true if a given aura instance ID will produce secret values if queried.
```lua
C_Secrets.ShouldUnitAuraInstanceBeSecret(unit: UnitToken, auraInstanceID: number) -> isAuraSecret: bool
```
Flags: secret args only when untainted

#### C_Secrets.ShouldUnitAuraSlotBeSecret
> Returns true if a given aura slot ID will produce secret values if queried.
```lua
C_Secrets.ShouldUnitAuraSlotBeSecret(unit: UnitToken, slot: number) -> isAuraSecret: bool
```
Flags: secret args only when untainted

#### C_Secrets.ShouldUnitComparisonBeSecret
> Returns true if queries that compare units will produce secret values.
```lua
C_Secrets.ShouldUnitComparisonBeSecret(unit1: UnitToken, unit2: UnitToken) -> isUnitComparisonSecret: bool
```
Flags: secret args only when untainted

#### C_Secrets.ShouldUnitHealthMaxBeSecret
> Returns true if queries for maximum unit health will produce secret values.
```lua
C_Secrets.ShouldUnitHealthMaxBeSecret(unit: UnitToken) -> isUnitHealthMaxSecret: bool
```
Flags: secret args only when untainted

#### C_Secrets.ShouldUnitIdentityBeSecret
> Returns true if queries for unit identity (such as name or GUID) will produce secret values.
```lua
C_Secrets.ShouldUnitIdentityBeSecret(unit: UnitToken) -> isUnitIdentitySecret: bool
```
Flags: secret args only when untainted

#### C_Secrets.ShouldUnitPowerBeSecret
> Returns true if queries for unit power will produce secret values.
```lua
C_Secrets.ShouldUnitPowerBeSecret(unit: UnitToken, powerType: PowerType?) -> isUnitPowerSecret: bool
```
Flags: secret args only when untainted

#### C_Secrets.ShouldUnitPowerMaxBeSecret
> Returns true if queries for maximum unit power will produce secret values.
```lua
C_Secrets.ShouldUnitPowerMaxBeSecret(unit: UnitToken, powerType: PowerType?) -> isUnitPowerMaxSecret: bool
```
Flags: secret args only when untainted

#### C_Secrets.ShouldUnitSpellCastBeSecret
> Returns true if queries for spell casting information for a unit would produce secret values when queried.
```lua
C_Secrets.ShouldUnitSpellCastBeSecret(unit: UnitToken, spellIdentifier: SpellIdentifier) -> isSpellCastSecret: bool
```
Flags: secret args only when untainted

#### C_Secrets.ShouldUnitSpellCastingBeSecret
> Returns true if queries for spell casting information for a specific unit will generally produce secret values.
```lua
C_Secrets.ShouldUnitSpellCastingBeSecret(unit: UnitToken) -> isSpellCastingSecret: bool
```
Flags: secret args only when untainted

#### C_Secrets.ShouldUnitStatsBeSecret
> Returns true if queries for unit statistics will produce secret values.
```lua
C_Secrets.ShouldUnitStatsBeSecret() -> hasSecretStats: bool
```

#### C_Secrets.ShouldUnitThreatStateBeSecret
> Returns true if queries for unit threat status will produce secret values.
```lua
C_Secrets.ShouldUnitThreatStateBeSecret(unit: UnitToken, mobUnit: UnitToken?) -> isUnitThreatSecret: bool
```
Flags: secret args only when untainted

#### C_Secrets.ShouldUnitThreatValuesBeSecret
> Returns true if queries for unit threat values will produce secret values.
```lua
C_Secrets.ShouldUnitThreatValuesBeSecret(unit: UnitToken, mobUnit: UnitToken) -> isUnitThreatSecret: bool
```
Flags: secret args only when untainted

