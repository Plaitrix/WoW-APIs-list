# Bank (`C_Bank`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_Bank.AreAnyBankTypesViewable()` | areAnyBankTypesViewable | ✅ | ✅ |  |
| `C_Bank.AutoDepositItemsIntoBank(bankType)` |  | ✅ | ✅ |  |
| `C_Bank.BankBagTypeAndIDToInvSlot(bankType, slotIndex)` | slot | ✅ | ✅ |  |
| `C_Bank.CanDepositMoney(bankType)` | canDepositMoney | ✅ | ✅ |  |
| `C_Bank.CanPurchaseBankTab(bankType)` | canPurchaseBankTab | ✅ | ✅ |  |
| `C_Bank.CanUseBank(bankType)` | canUseBank | ✅ | ✅ |  |
| `C_Bank.CanViewBank(bankType)` | canViewBank | ✅ | ✅ |  |
| `C_Bank.CanWithdrawMoney(bankType)` | canWithdrawMoney | ✅ | ✅ |  |
| `C_Bank.CloseBankFrame()` |  | ✅ | ✅ |  |
| `C_Bank.DepositMoney(bankType, amount)` |  | ✅ | ✅ |  |
| `C_Bank.DoesBankTypeSupportAutoDeposit(bankType)` | doesBankTypeSupportAutoDeposit | ✅ | ✅ |  |
| `C_Bank.DoesBankTypeSupportMoneyTransfer(bankType)` | doesBankTypeSupportMoneyTransfer | ✅ | ✅ |  |
| `C_Bank.FetchBankLockedReason(bankType)` | reason | ✅ | ✅ |  |
| `C_Bank.FetchDepositedMoney(bankType)` | amount | ✅ | ✅ |  |
| `C_Bank.FetchMaxNumBankTabs(bankType)` | numPurchasedBankTabs | ✅ | ✅ |  |
| `C_Bank.FetchNextPurchasableBankTabData(bankType)` | nextPurchasableTabData | ✅ | ✅ |  |
| `C_Bank.FetchNumPurchasedBankTabs(bankType)` | numPurchasedBankTabs | ✅ | ✅ |  |
| `C_Bank.FetchPurchasedBankTabData(bankType)` | purchasedBankTabData | ✅ | ✅ |  |
| `C_Bank.FetchPurchasedBankTabIDs(bankType)` | purchasedBankTabIDs | ✅ | ✅ |  |
| `C_Bank.FetchViewableBankTypes()` | viewableBankTypes | ✅ | ✅ |  |
| `C_Bank.HasMaxBankTabs(bankType)` | hasMaxBankTabs | ✅ | ✅ |  |
| `C_Bank.IsItemAllowedInBankType(bankType, itemLocation)` | isItemAllowedInBankType | ✅ | ✅ |  |
| `C_Bank.PurchaseBankTab(bankType)` |  | ✅ | ✅ | restricted |
| `C_Bank.ShouldUsePlayerBagsInBank()` | shouldUsePlayerBagsInBank | ✅ | ✅ |  |
| `C_Bank.UpdateBankTabSettings(bankType, tabID, tabName, tabIcon, depositFlags)` |  | ✅ | ✅ |  |
| `C_Bank.WithdrawMoney(bankType, amount)` |  | ✅ | ✅ |  |

### Signatures

#### C_Bank.AreAnyBankTypesViewable
```lua
C_Bank.AreAnyBankTypesViewable() -> areAnyBankTypesViewable: bool
```

#### C_Bank.AutoDepositItemsIntoBank
```lua
C_Bank.AutoDepositItemsIntoBank(bankType: BankType)
```
Flags: secret args only when untainted

#### C_Bank.BankBagTypeAndIDToInvSlot
```lua
C_Bank.BankBagTypeAndIDToInvSlot(bankType: BankType, slotIndex: luaIndex) -> slot: number?
```
Flags: secret args only when untainted

#### C_Bank.CanDepositMoney
```lua
C_Bank.CanDepositMoney(bankType: BankType) -> canDepositMoney: bool
```
Flags: secret args only when untainted

#### C_Bank.CanPurchaseBankTab
```lua
C_Bank.CanPurchaseBankTab(bankType: BankType) -> canPurchaseBankTab: bool
```
Flags: secret args only when untainted

#### C_Bank.CanUseBank
```lua
C_Bank.CanUseBank(bankType: BankType) -> canUseBank: bool
```
Flags: secret args only when untainted

#### C_Bank.CanViewBank
```lua
C_Bank.CanViewBank(bankType: BankType) -> canViewBank: bool
```
Flags: secret args only when untainted

#### C_Bank.CanWithdrawMoney
```lua
C_Bank.CanWithdrawMoney(bankType: BankType) -> canWithdrawMoney: bool
```
Flags: secret args only when untainted

#### C_Bank.CloseBankFrame
```lua
C_Bank.CloseBankFrame()
```

#### C_Bank.DepositMoney
```lua
C_Bank.DepositMoney(bankType: BankType, amount: WOWMONEY)
```
Flags: secret args only when untainted

#### C_Bank.DoesBankTypeSupportAutoDeposit
```lua
C_Bank.DoesBankTypeSupportAutoDeposit(bankType: BankType) -> doesBankTypeSupportAutoDeposit: bool
```
Flags: secret args only when untainted

#### C_Bank.DoesBankTypeSupportMoneyTransfer
```lua
C_Bank.DoesBankTypeSupportMoneyTransfer(bankType: BankType) -> doesBankTypeSupportMoneyTransfer: bool
```
Flags: secret args only when untainted

#### C_Bank.FetchBankLockedReason
```lua
C_Bank.FetchBankLockedReason(bankType: BankType) -> reason: BankLockedReason?
```
Flags: secret args only when untainted

#### C_Bank.FetchDepositedMoney
```lua
C_Bank.FetchDepositedMoney(bankType: BankType) -> amount: WOWMONEY
```
Flags: secret args only when untainted

#### C_Bank.FetchMaxNumBankTabs
```lua
C_Bank.FetchMaxNumBankTabs(bankType: BankType) -> numPurchasedBankTabs: number
```
Flags: secret args only when untainted

#### C_Bank.FetchNextPurchasableBankTabData
```lua
C_Bank.FetchNextPurchasableBankTabData(bankType: BankType) -> nextPurchasableTabData: PurchasableBankTabData?
```
Flags: secret args only when untainted

#### C_Bank.FetchNumPurchasedBankTabs
```lua
C_Bank.FetchNumPurchasedBankTabs(bankType: BankType) -> numPurchasedBankTabs: number
```
Flags: secret args only when untainted

#### C_Bank.FetchPurchasedBankTabData
```lua
C_Bank.FetchPurchasedBankTabData(bankType: BankType) -> purchasedBankTabData: BankTabData[]
```
Flags: secret args only when untainted

#### C_Bank.FetchPurchasedBankTabIDs
```lua
C_Bank.FetchPurchasedBankTabIDs(bankType: BankType) -> purchasedBankTabIDs: BagIndex[]
```
Flags: secret args only when untainted

#### C_Bank.FetchViewableBankTypes
```lua
C_Bank.FetchViewableBankTypes() -> viewableBankTypes: BankType[]
```

#### C_Bank.HasMaxBankTabs
```lua
C_Bank.HasMaxBankTabs(bankType: BankType) -> hasMaxBankTabs: bool
```
Flags: secret args only when untainted

#### C_Bank.IsItemAllowedInBankType
```lua
C_Bank.IsItemAllowedInBankType(bankType: BankType, itemLocation: ItemLocationMixin) -> isItemAllowedInBankType: bool
```
Flags: secret args only when untainted

#### C_Bank.PurchaseBankTab
```lua
C_Bank.PurchaseBankTab(bankType: BankType)
```
Flags: restricted, secret args only when untainted

#### C_Bank.ShouldUsePlayerBagsInBank
```lua
C_Bank.ShouldUsePlayerBagsInBank() -> shouldUsePlayerBagsInBank: bool
```

#### C_Bank.UpdateBankTabSettings
```lua
C_Bank.UpdateBankTabSettings(bankType: BankType, tabID: BagIndex, tabName: cstring, tabIcon: cstring, depositFlags: BagSlotFlags)
```
Flags: secret args only when untainted

#### C_Bank.WithdrawMoney
```lua
C_Bank.WithdrawMoney(bankType: BankType, amount: WOWMONEY)
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `BANKFRAME_CLOSED` |  | ✅ | ✅ |  |
| `BANKFRAME_OPENED` |  | ✅ | ✅ |  |
| `BANK_BAG_SLOT_FLAGS_UPDATED` | slot | ✅ | ✅ |  |
| `BANK_TABS_CHANGED` | bankType | ✅ | ✅ |  |
| `BANK_TAB_SETTINGS_UPDATED` | bankType | ✅ | ✅ |  |
| `PLAYERBANKSLOTS_CHANGED` | slot | ✅ | ✅ |  |
| `PLAYER_ACCOUNT_BANK_TAB_SLOTS_CHANGED` | slot | ✅ | ✅ |  |

## Tables (enums and structures)

### BankLockedReason (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | BankLockedReason | = 0 |
| `NoAccountInventoryLock` | BankLockedReason | = 1 |
| `BankDisabled` | BankLockedReason | = 2 |
| `BankConversionFailed` | BankLockedReason | = 3 |

### BankTabData (Structure)
| Field | Type | Notes |
|---|---|---|
| `ID` | number |  |
| `bankType` | BankType |  |
| `name` | cstring |  |
| `icon` | fileID |  |
| `depositFlags` | BagSlotFlags |  |
| `tabCleanupConfirmation` | cstring |  |
| `tabNameEditBoxHeader` | cstring |  |

### PurchasableBankTabData (Structure)
| Field | Type | Notes |
|---|---|---|
| `tabCost` | BigUInteger |  |
| `canAfford` | bool |  |
| `purchasePromptTitle` | cstring |  |
| `purchasePromptBody` | cstring |  |
| `purchasePromptConfirmation` | cstring |  |

