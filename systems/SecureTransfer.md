# SecureTransfer (`C_SecureTransfer`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_SecureTransfer.AcceptTrade()` |  | restricted |
| `C_SecureTransfer.Cancel()` |  | restricted |
| `C_SecureTransfer.CompleteHousingPurchase()` |  | restricted |
| `C_SecureTransfer.CompleteHousingVCPurchase()` |  | restricted |
| `C_SecureTransfer.GetHousingPurchaseCost()` | totalCost | restricted |
| `C_SecureTransfer.GetHousingPurchaseQuantity()` | quantity | restricted |
| `C_SecureTransfer.GetHousingVCPurchaseProductID()` | productID | restricted |
| `C_SecureTransfer.GetMailReceiveInfo()` | mailInfo | restricted |
| `C_SecureTransfer.GetMailSendInfo()` | mailInfo | restricted |
| `C_SecureTransfer.GetTradePartner()` | name | restricted |
| `C_SecureTransfer.GetVCPurchaseProductID()` | productID | restricted |
| `C_SecureTransfer.SendMail()` |  | restricted |
| `C_SecureTransfer.ShouldShowTradeOfferWarning()` | shouldShow | restricted |
| `C_SecureTransfer.ShouldShowTradeRMTWarning()` | shouldShow | restricted |
| `C_SecureTransfer.TakeMailMoney()` |  | restricted |

### Signatures

#### C_SecureTransfer.AcceptTrade
```lua
C_SecureTransfer.AcceptTrade()
```
Flags: restricted

#### C_SecureTransfer.Cancel
```lua
C_SecureTransfer.Cancel()
```
Flags: restricted

#### C_SecureTransfer.CompleteHousingPurchase
```lua
C_SecureTransfer.CompleteHousingPurchase()
```
Flags: restricted

#### C_SecureTransfer.CompleteHousingVCPurchase
```lua
C_SecureTransfer.CompleteHousingVCPurchase()
```
Flags: restricted

#### C_SecureTransfer.GetHousingPurchaseCost
```lua
C_SecureTransfer.GetHousingPurchaseCost() -> totalCost: number
```
Flags: restricted

#### C_SecureTransfer.GetHousingPurchaseQuantity
```lua
C_SecureTransfer.GetHousingPurchaseQuantity() -> quantity: number
```
Flags: restricted

#### C_SecureTransfer.GetHousingVCPurchaseProductID
```lua
C_SecureTransfer.GetHousingVCPurchaseProductID() -> productID: number
```
Flags: restricted

#### C_SecureTransfer.GetMailReceiveInfo
```lua
C_SecureTransfer.GetMailReceiveInfo() -> mailInfo: MailReceiveInfo
```
Flags: restricted

#### C_SecureTransfer.GetMailSendInfo
```lua
C_SecureTransfer.GetMailSendInfo() -> mailInfo: MailSendInfo
```
Flags: restricted

#### C_SecureTransfer.GetTradePartner
```lua
C_SecureTransfer.GetTradePartner() -> name: string?
```
Flags: restricted

#### C_SecureTransfer.GetVCPurchaseProductID
```lua
C_SecureTransfer.GetVCPurchaseProductID() -> productID: number
```
Flags: restricted

#### C_SecureTransfer.SendMail
```lua
C_SecureTransfer.SendMail()
```
Flags: restricted

#### C_SecureTransfer.ShouldShowTradeOfferWarning
```lua
C_SecureTransfer.ShouldShowTradeOfferWarning() -> shouldShow: bool
```
Flags: restricted

#### C_SecureTransfer.ShouldShowTradeRMTWarning
```lua
C_SecureTransfer.ShouldShowTradeRMTWarning() -> shouldShow: bool
```
Flags: restricted

#### C_SecureTransfer.TakeMailMoney
```lua
C_SecureTransfer.TakeMailMoney()
```
Flags: restricted

## Events

| Event | Payload | Notes |
|---|---|---|
| `SECURE_TRANSFER_CANCEL` |  |  |
| `SECURE_TRANSFER_CONFIRM_SEND_MAIL` |  |  |
| `SECURE_TRANSFER_CONFIRM_TAKE_MAIL_MONEY` |  |  |
| `SECURE_TRANSFER_CONFIRM_TRADE_ACCEPT` |  |  |
| `SECURE_TRANSFER_CONFIRM_VC_PRODUCT_PURCHASE` |  |  |
| `SECURE_TRANSFER_HOUSING_CURRENCY_PURCHASE_CONFIRMATION` |  |  |

## Tables (enums and structures)

### MailReceiveInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `sender` | string |  |
| `money` | number |  |

### MailSendInfo (Structure)
| Field | Type | Notes |
|---|---|---|
| `target` | string |  |
| `sendMoney` | number |  |

