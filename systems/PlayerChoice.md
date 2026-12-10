# PlayerChoice (`C_PlayerChoice`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_PlayerChoice.GetCurrentPlayerChoiceInfo()` | choiceInfo | ✅ | ✅ |  |
| `C_PlayerChoice.GetNumRerolls()` | numRerolls | ✅ | ✅ |  |
| `C_PlayerChoice.GetRemainingTime()` | remainingTime | ✅ | ✅ |  |
| `C_PlayerChoice.IsWaitingForPlayerChoiceResponse()` | isWaitingForResponse | ✅ | ✅ |  |
| `C_PlayerChoice.OnUIClosed()` |  | ✅ | ✅ |  |
| `C_PlayerChoice.RequestRerollPlayerChoice()` |  | ✅ | ✅ |  |
| `C_PlayerChoice.SendPlayerChoiceResponse(responseID)` |  | ✅ | ✅ |  |

### Signatures

#### C_PlayerChoice.GetCurrentPlayerChoiceInfo
```lua
C_PlayerChoice.GetCurrentPlayerChoiceInfo() -> choiceInfo: PlayerChoiceInfo
```

#### C_PlayerChoice.GetNumRerolls
```lua
C_PlayerChoice.GetNumRerolls() -> numRerolls: number
```

#### C_PlayerChoice.GetRemainingTime
```lua
C_PlayerChoice.GetRemainingTime() -> remainingTime: number?
```

#### C_PlayerChoice.IsWaitingForPlayerChoiceResponse
```lua
C_PlayerChoice.IsWaitingForPlayerChoiceResponse() -> isWaitingForResponse: bool
```

#### C_PlayerChoice.OnUIClosed
```lua
C_PlayerChoice.OnUIClosed()
```

#### C_PlayerChoice.RequestRerollPlayerChoice
```lua
C_PlayerChoice.RequestRerollPlayerChoice()
```

#### C_PlayerChoice.SendPlayerChoiceResponse
```lua
C_PlayerChoice.SendPlayerChoiceResponse(responseID: number)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `PLAYER_CHOICE_CLOSE` |  | ✅ | ✅ |  |
| `PLAYER_CHOICE_UPDATE` |  | ✅ | ✅ | unique |

## Tables (enums and structures)

### PlayerChoiceInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `objectGUID` | WOWGUID |  |
| `choiceID` | number |  |
| `questionText` | string |  |
| `pendingChoiceText` | string |  |
| `uiTextureKit` | textureKit |  |
| `hideWarboardHeader` | bool |  |
| `keepOpenAfterChoice` | bool |  |
| `requiresSelection` | bool |  |
| `hideAnswerArt` | bool |  |
| `playerChoiceLayout` | PlayerChoiceLayout |  |
| `options` | PlayerChoiceOptionInfo[] |  |
| `soundKitID` | number? |  |
| `closeUISoundKitID` | number? |  |

### PlayerChoiceOptionButtonInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | number |  |
| `text` | string |  |
| `disabled` | bool |  |
| `showCheckmark` | bool |  |
| `hideButtonShowText` | bool |  |
| `selected` | bool |  |
| `confirmation` | string? |  |
| `tooltip` | string? |  |
| `rewardQuestID` | number? |  |
| `soundKitID` | number? |  |
| `listText` | string? |  |

### PlayerChoiceOptionInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `id` | number |  |
| `description` | string |  |
| `header` | string |  |
| `choiceArtID` | number |  |
| `desaturatedArt` | bool |  |
| `disabledOption` | bool |  |
| `hasRewards` | bool |  |
| `rewardInfo` | PlayerChoiceOptionRewardInfo |  |
| `uiTextureKit` | textureKit |  |
| `maxStacks` | number |  |
| `buttons` | PlayerChoiceOptionButtonInfo[] |  |
| `widgetSetID` | number? |  |
| `spellID` | number? |  |
| `rarity` | PlayerChoiceRarity? |  |
| `typeArtID` | number? |  |
| `headerIconAtlasElement` | string? |  |
| `subHeader` | string? |  |
| `consolidateWidgets` | bool |  |

### PlayerChoiceOptionRewardInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `currencyRewards` | PlayerChoiceRewardCurrencyInfo[] |  |
| `itemRewards` | PlayerChoiceRewardItemInfo[] |  |
| `repRewards` | PlayerChoiceRewardReputationInfo[] |  |

### PlayerChoiceRarity (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Common` | PlayerChoiceRarity | = 0 |
| `Uncommon` | PlayerChoiceRarity | = 1 |
| `Rare` | PlayerChoiceRarity | = 2 |
| `Epic` | PlayerChoiceRarity | = 3 |

### PlayerChoiceRewardCurrencyInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `currencyId` | number |  |
| `name` | string |  |
| `currencyTexture` | number |  |
| `quantity` | number |  |
| `isCurrencyContainer` | bool |  |

### PlayerChoiceRewardItemInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `itemId` | number |  |
| `name` | string |  |
| `quantity` | number |  |

### PlayerChoiceRewardReputationInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `factionId` | number |  |
| `quantity` | number |  |

