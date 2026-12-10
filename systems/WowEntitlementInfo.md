# WowEntitlementInfo (`C_WowEntitlementInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `ENTITLEMENT_DELIVERED` | entitlementType, textureID, name, payloadID, showFancyToast | ✅ | ✅ |  |
| `RAF_ENTITLEMENT_DELIVERED` | entitlementType, textureID, name, payloadID, showFancyToast, rafVersion | ✅ | ✅ |  |

## Tables (enums and structures)

### WoWEntitlementType (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Item` | WoWEntitlementType | = 0 |
| `Mount` | WoWEntitlementType | = 1 |
| `Battlepet` | WoWEntitlementType | = 2 |
| `Toy` | WoWEntitlementType | = 3 |
| `Appearance` | WoWEntitlementType | = 4 |
| `AppearanceSet` | WoWEntitlementType | = 5 |
| `GameTime` | WoWEntitlementType | = 6 |
| `Title` | WoWEntitlementType | = 7 |
| `Illusion` | WoWEntitlementType | = 8 |
| `Invalid` | WoWEntitlementType | = 9 |

