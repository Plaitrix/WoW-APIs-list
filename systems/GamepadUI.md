# GamepadUI (`C_GamepadUI`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_GamepadUI.GetFirstGamepadActionBarStorageSlotIndexForActiveStance()` | activeStanceFirstGamepadStorageSlotIndex | ✅ | ✅ |  |
| `C_GamepadUI.GetFirstGamepadActionStorageSlotIndex()` | firstGamepadActionStorageSlotIndex | ✅ | ✅ |  |
| `C_GamepadUI.GetFirstGamepadPetActionStorageSlotIndex()` | firstGamepadPetActionStorageSlotID | ✅ | ✅ |  |
| `C_GamepadUI.IsValidGamepadActionStorageSlotIndex(gamepadActionStorageSlotIndex)` | isValid | ✅ | ✅ |  |
| `C_GamepadUI.IsValidGamepadPossessBarStorageSlotIndex(gamepadPossessBarStorageSlotIndex)` | isValid | ✅ | ✅ |  |

### Signatures

#### C_GamepadUI.GetFirstGamepadActionBarStorageSlotIndexForActiveStance
```lua
C_GamepadUI.GetFirstGamepadActionBarStorageSlotIndexForActiveStance() -> activeStanceFirstGamepadStorageSlotIndex: luaIndex?
```

#### C_GamepadUI.GetFirstGamepadActionStorageSlotIndex
```lua
C_GamepadUI.GetFirstGamepadActionStorageSlotIndex() -> firstGamepadActionStorageSlotIndex: luaIndex
```

#### C_GamepadUI.GetFirstGamepadPetActionStorageSlotIndex
```lua
C_GamepadUI.GetFirstGamepadPetActionStorageSlotIndex() -> firstGamepadPetActionStorageSlotID: luaIndex
```

#### C_GamepadUI.IsValidGamepadActionStorageSlotIndex
```lua
C_GamepadUI.IsValidGamepadActionStorageSlotIndex(gamepadActionStorageSlotIndex: luaIndex) -> isValid: bool
```
Flags: secret args only when untainted

#### C_GamepadUI.IsValidGamepadPossessBarStorageSlotIndex
```lua
C_GamepadUI.IsValidGamepadPossessBarStorageSlotIndex(gamepadPossessBarStorageSlotIndex: luaIndex) -> isValid: bool
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `GAMEPAD_POSSESS_BAR_OVERRIDE_CHANGED` | oldOverride, newOverride | ✅ | ✅ | unique |
| `GAMEPAD_STANCE_BAR_OVERRIDE_CHANGED` | oldOverride, newOverride | ✅ | ✅ | unique |

## Tables (enums and structures)

### GamepadActionBarConstants (Constants)
| Field | Type | Notes |
|---|---|---|
| `NUM_SLOTS_PER_GAMEPAD_ACTION_BAR_GROUP` | number |  |
| `NUM_GROUPS_PER_GAMEPAD_ACTION_BAR` | number |  |
| `NUM_SLOTS_PER_GAMEPAD_ACTION_BAR` | number |  |
| `NUM_PAGEABLE_BARS_IN_GAMEPAD_ACTION_BAR_PAGE_UNIT` | number |  |
| `NUM_PAGEABLE_SLOTS_PER_GAMEPAD_ACTION_BAR_PAGE_UNIT_STANDARD_PAGE` | number |  |
| `NUM_RESERVED_SLOTS_PER_GAMEPAD_ACTION_BAR_PAGE_UNIT` | number |  |
| `NUM_PAGES_PER_GAMEPAD_ACTION_BAR_PAGE_UNIT` | number |  |
| `NUM_STANDARD_PAGES_PER_GAMEPAD_ACTION_BAR_PAGE_UNIT` | number |  |
| `GAMEPAD_ACTION_BAR_PAGE_UNIT_SPECIAL_PAGE_INDEX` | number |  |
| `NUM_PAGEABLE_SLOTS_PER_GAMEPAD_ACTION_BAR_PAGE_UNIT` | number |  |
| `NUM_GAMEPAD_STANCE_ACTION_BARS` | number |  |

### GamepadPossessBarOverride (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `SpecialPageTopBar` | GamepadPossessBarOverride | = 1 |
| `Page1LeftBar` | GamepadPossessBarOverride | = 2 |
| `Page1RightBar` | GamepadPossessBarOverride | = 3 |
| `Page1BottomBar` | GamepadPossessBarOverride | = 4 |
| `Page2TopBar` | GamepadPossessBarOverride | = 5 |
| `Page2LeftBar` | GamepadPossessBarOverride | = 6 |
| `Page2RightBar` | GamepadPossessBarOverride | = 7 |
| `Page2BottomBar` | GamepadPossessBarOverride | = 8 |
| `Page3TopBar` | GamepadPossessBarOverride | = 9 |
| `Page3LeftBar` | GamepadPossessBarOverride | = 10 |
| `Page3RightBar` | GamepadPossessBarOverride | = 11 |
| `Page3BottomBar` | GamepadPossessBarOverride | = 12 |

### GamepadStanceBarOverride (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `None` | GamepadStanceBarOverride | = 1 |
| `Page1LeftBar` | GamepadStanceBarOverride | = 2 |
| `Page1RightBar` | GamepadStanceBarOverride | = 3 |
| `Page1BottomBar` | GamepadStanceBarOverride | = 4 |
| `Page2TopBar` | GamepadStanceBarOverride | = 5 |
| `Page2LeftBar` | GamepadStanceBarOverride | = 6 |
| `Page2RightBar` | GamepadStanceBarOverride | = 7 |
| `Page2BottomBar` | GamepadStanceBarOverride | = 8 |
| `Page3TopBar` | GamepadStanceBarOverride | = 9 |
| `Page3LeftBar` | GamepadStanceBarOverride | = 10 |
| `Page3RightBar` | GamepadStanceBarOverride | = 11 |
| `Page3BottomBar` | GamepadStanceBarOverride | = 12 |

