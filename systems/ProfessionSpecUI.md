# ProfessionSpecUI (`C_ProfSpecs`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_ProfSpecs.CanRefundPath(pathID, configID)` | canRefund | ✅ | ✅ |  |
| `C_ProfSpecs.CanUnlockTab(tabTreeID, configID)` | canUnlock | ✅ | ✅ |  |
| `C_ProfSpecs.GetChildrenForPath(pathID)` | childIDs | ✅ | ✅ |  |
| `C_ProfSpecs.GetConfigIDForSkillLine(skillLineID)` | configID | ✅ | ✅ |  |
| `C_ProfSpecs.GetCurrencyInfoForSkillLine(skillLineID)` | info | ✅ | ✅ |  |
| `C_ProfSpecs.GetDefaultSpecSkillLine()` | defaultSpecSkillLine | ✅ | ✅ |  |
| `C_ProfSpecs.GetDescriptionForPath(pathID)` | description | ✅ | ✅ |  |
| `C_ProfSpecs.GetDescriptionForPerk(perkID)` | description | ✅ | ✅ |  |
| `C_ProfSpecs.GetEntryIDForPerk(perkID)` | entryID | ✅ | ✅ |  |
| `C_ProfSpecs.GetNewSpecReminderProfName()` | profName | ✅ | ✅ |  |
| `C_ProfSpecs.GetPerksForPath(pathID)` | perkInfos | ✅ | ✅ |  |
| `C_ProfSpecs.GetRootPathForTab(tabTreeID)` | rootPathID | ✅ | ✅ |  |
| `C_ProfSpecs.GetSourceTextForPath(pathID, configID)` | sourceText | ✅ | ✅ |  |
| `C_ProfSpecs.GetSpecTabIDsForSkillLine(skillLineID)` | specTabIDs | ✅ | ✅ |  |
| `C_ProfSpecs.GetSpecTabInfo()` | specTabInfo | ✅ | ✅ |  |
| `C_ProfSpecs.GetSpendCurrencyForPath(pathID)` | currencyID | ✅ | ✅ |  |
| `C_ProfSpecs.GetSpendEntryForPath(pathID)` | entryID | ✅ | ✅ |  |
| `C_ProfSpecs.GetStateForPath(pathID, configID)` | state | ✅ | ✅ |  |
| `C_ProfSpecs.GetStateForPerk(perkID, configID)` | state | ✅ | ✅ |  |
| `C_ProfSpecs.GetStateForTab(tabTreeID, configID)` | tabInfo | ✅ | ✅ |  |
| `C_ProfSpecs.GetTabInfo(tabTreeID)` | tabInfo | ✅ | ✅ |  |
| `C_ProfSpecs.GetUnlockEntryForPath(pathID)` | entryID | ✅ | ✅ |  |
| `C_ProfSpecs.GetUnlockRankForPerk(perkID)` | unlockRank | ✅ | ✅ |  |
| `C_ProfSpecs.ShouldShowPointsReminder()` | showReminder | ✅ | ✅ |  |
| `C_ProfSpecs.ShouldShowPointsReminderForSkillLine(skillLineID)` | showReminder | ✅ | ✅ |  |
| `C_ProfSpecs.ShouldShowSpecTab()` | showSpecTab | ✅ | ✅ |  |
| `C_ProfSpecs.SkillLineHasSpecialization(skillLineID)` | hasSpecialization | ✅ | ✅ |  |

### Signatures

#### C_ProfSpecs.CanRefundPath
```lua
C_ProfSpecs.CanRefundPath(pathID: number, configID: number) -> canRefund: bool
```
Flags: secret args only when untainted

#### C_ProfSpecs.CanUnlockTab
```lua
C_ProfSpecs.CanUnlockTab(tabTreeID: number, configID: number) -> canUnlock: bool
```
Flags: secret args only when untainted

#### C_ProfSpecs.GetChildrenForPath
```lua
C_ProfSpecs.GetChildrenForPath(pathID: number) -> childIDs: number[]
```
Flags: secret args only when untainted

#### C_ProfSpecs.GetConfigIDForSkillLine
```lua
C_ProfSpecs.GetConfigIDForSkillLine(skillLineID: number) -> configID: number
```
Flags: secret args only when untainted

#### C_ProfSpecs.GetCurrencyInfoForSkillLine
```lua
C_ProfSpecs.GetCurrencyInfoForSkillLine(skillLineID: number) -> info: SpecializationCurrencyInfo
```
Flags: secret args only when untainted

#### C_ProfSpecs.GetDefaultSpecSkillLine
```lua
C_ProfSpecs.GetDefaultSpecSkillLine() -> defaultSpecSkillLine: number?
```

#### C_ProfSpecs.GetDescriptionForPath
```lua
C_ProfSpecs.GetDescriptionForPath(pathID: number) -> description: string
```
Flags: secret args only when untainted

#### C_ProfSpecs.GetDescriptionForPerk
```lua
C_ProfSpecs.GetDescriptionForPerk(perkID: number) -> description: string
```
Flags: secret args only when untainted

#### C_ProfSpecs.GetEntryIDForPerk
```lua
C_ProfSpecs.GetEntryIDForPerk(perkID: number) -> entryID: number
```
Flags: secret args only when untainted

#### C_ProfSpecs.GetNewSpecReminderProfName
```lua
C_ProfSpecs.GetNewSpecReminderProfName() -> profName: cstring?
```

#### C_ProfSpecs.GetPerksForPath
```lua
C_ProfSpecs.GetPerksForPath(pathID: number) -> perkInfos: SpecPerkInfo[]
```
Flags: secret args only when untainted

#### C_ProfSpecs.GetRootPathForTab
```lua
C_ProfSpecs.GetRootPathForTab(tabTreeID: number) -> rootPathID: number?
```
Flags: secret args only when untainted

#### C_ProfSpecs.GetSourceTextForPath
```lua
C_ProfSpecs.GetSourceTextForPath(pathID: number, configID: number) -> sourceText: cstring
```
Flags: secret args only when untainted

#### C_ProfSpecs.GetSpecTabIDsForSkillLine
```lua
C_ProfSpecs.GetSpecTabIDsForSkillLine(skillLineID: number) -> specTabIDs: number[]
```
Flags: secret args only when untainted

#### C_ProfSpecs.GetSpecTabInfo
```lua
C_ProfSpecs.GetSpecTabInfo() -> specTabInfo: SpecializationTabInfo
```

#### C_ProfSpecs.GetSpendCurrencyForPath
```lua
C_ProfSpecs.GetSpendCurrencyForPath(pathID: number) -> currencyID: number?
```
Flags: secret args only when untainted

#### C_ProfSpecs.GetSpendEntryForPath
```lua
C_ProfSpecs.GetSpendEntryForPath(pathID: number) -> entryID: number
```
Flags: secret args only when untainted

#### C_ProfSpecs.GetStateForPath
```lua
C_ProfSpecs.GetStateForPath(pathID: number, configID: number) -> state: ProfessionsSpecPathState
```
Flags: secret args only when untainted

#### C_ProfSpecs.GetStateForPerk
```lua
C_ProfSpecs.GetStateForPerk(perkID: number, configID: number) -> state: ProfessionsSpecPerkState
```
Flags: secret args only when untainted

#### C_ProfSpecs.GetStateForTab
```lua
C_ProfSpecs.GetStateForTab(tabTreeID: number, configID: number) -> tabInfo: ProfessionsSpecTabState
```
Flags: secret args only when untainted

#### C_ProfSpecs.GetTabInfo
```lua
C_ProfSpecs.GetTabInfo(tabTreeID: number) -> tabInfo: ProfTabInfo?
```
Flags: secret args only when untainted

#### C_ProfSpecs.GetUnlockEntryForPath
```lua
C_ProfSpecs.GetUnlockEntryForPath(pathID: number) -> entryID: number
```
Flags: secret args only when untainted

#### C_ProfSpecs.GetUnlockRankForPerk
```lua
C_ProfSpecs.GetUnlockRankForPerk(perkID: number) -> unlockRank: number?
```
Flags: secret args only when untainted

#### C_ProfSpecs.ShouldShowPointsReminder
```lua
C_ProfSpecs.ShouldShowPointsReminder() -> showReminder: bool
```

#### C_ProfSpecs.ShouldShowPointsReminderForSkillLine
```lua
C_ProfSpecs.ShouldShowPointsReminderForSkillLine(skillLineID: number) -> showReminder: bool
```
Flags: secret args only when untainted

#### C_ProfSpecs.ShouldShowSpecTab
```lua
C_ProfSpecs.ShouldShowSpecTab() -> showSpecTab: bool
```

#### C_ProfSpecs.SkillLineHasSpecialization
```lua
C_ProfSpecs.SkillLineHasSpecialization(skillLineID: number) -> hasSpecialization: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `SKILL_LINE_SPECS_RANKS_CHANGED` |  | ✅ | ✅ | unique |
| `SKILL_LINE_SPECS_UNLOCKED` | skillLineID, tradeSkillID | ✅ | ✅ | unique |

