# NamePlate (`C_NamePlate`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ❔ unverified

## Functions

| Function | Returns | Flags |
|---|---|---|
| `C_NamePlate.GetNamePlateForUnit(unitToken, includeForbidden)` | nameplate |  |
| `C_NamePlate.GetNamePlateSize()` | width, height |  |
| `C_NamePlate.GetNamePlates()` | nameplates |  |
| `C_NamePlate.SetNamePlateSize(width, height)` |  | restricted |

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

