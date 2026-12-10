# NamePlate (`C_NamePlate`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_NamePlate.GetNamePlateForUnit(unitToken, includeForbidden)` | nameplate | ✅ | ✅ |  |
| `C_NamePlate.GetNamePlateSize()` | width, height | ✅ | ✅ |  |
| `C_NamePlate.GetNamePlates()` | nameplates | ✅ | ✅ |  |
| `C_NamePlate.SetNamePlateSize(width, height)` |  | ✅ | ✅ | restricted |

### Signatures

#### C_NamePlate.GetNamePlateForUnit
```lua
C_NamePlate.GetNamePlateForUnit(unitToken: UnitTokenNamePlate, includeForbidden: bool) -> nameplate: NamePlateFrame
```
Flags: secret args only when untainted

#### C_NamePlate.GetNamePlateSize
```lua
C_NamePlate.GetNamePlateSize() -> width: uiUnit, height: uiUnit
```

#### C_NamePlate.GetNamePlates
```lua
C_NamePlate.GetNamePlates() -> nameplates: NamePlateFrame[]
```

#### C_NamePlate.SetNamePlateSize
```lua
C_NamePlate.SetNamePlateSize(width: uiUnit, height: uiUnit)
```
Flags: restricted, secret args only when untainted

