# HousingBlueprintUI (`C_HousingBlueprint`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_HousingBlueprint.CanExportRoom(roomGUID)` | canExport | ✅ | ✅ |  |
| `C_HousingBlueprint.CanExportTypeFromCurrentLocation(type)` | locationValid | ✅ | ✅ |  |
| `C_HousingBlueprint.CanImportTypeFromCurrentLocation(type)` | locationValid | ✅ | ✅ |  |
| `C_HousingBlueprint.DeleteBlueprint(blueprintID)` |  | ✅ | ✅ |  |
| `C_HousingBlueprint.ExportBlueprint(type, name)` |  | ✅ | ✅ |  |
| `C_HousingBlueprint.ExportRoomBlueprint(name, roomGUID)` |  | ✅ | ✅ |  |
| `C_HousingBlueprint.GetBlueprintHyperlink(blueprintShareCode)` | hyperLink | ✅ | ✅ |  |
| `C_HousingBlueprint.GetBlueprintTypeForCode(shareCode)` | type | ✅ | ✅ |  |
| `C_HousingBlueprint.GetExportAvailability()` | availability | ✅ | ✅ |  |
| `C_HousingBlueprint.GetFeatureAvailability()` | blueprintsAvailability | ✅ | ✅ |  |
| `C_HousingBlueprint.GetImportAvailability()` | availability | ✅ | ✅ |  |
| `C_HousingBlueprint.ImportBlueprint(shareCode)` |  | ✅ | ✅ |  |
| `C_HousingBlueprint.IsShareCodeValid(shareCode)` | isValid | ✅ | ✅ |  |
| `C_HousingBlueprint.RenameBlueprint(blueprintID, newName)` |  | ✅ | ✅ |  |
| `C_HousingBlueprint.RequestBlueprintCollection()` |  | ✅ | ✅ |  |
| `C_HousingBlueprint.RequestBlueprintContents(shareCode)` |  | ✅ | ✅ |  |
| `C_HousingBlueprint.RequestBlueprintContentsForContext(shareCode, [optionalHouseGUID])` |  | ✅ | ✅ |  |
| `C_HousingBlueprint.StartImportRoomBlueprint(shareCode)` |  | ✅ | ✅ |  |
| `C_HousingBlueprint.UpdateBlueprintStringFromInput(inputShareCode)` | updatedShareCode | ✅ | ✅ |  |

### Signatures

#### C_HousingBlueprint.CanExportRoom
> Returns true if the specific room is allowed to be exported
```lua
C_HousingBlueprint.CanExportRoom(roomGUID: WOWGUID) -> canExport: bool
```
Flags: secret args only when untainted

#### C_HousingBlueprint.CanExportTypeFromCurrentLocation
> Returns true if the player's current location is a valid place to attempt to export a specific kind of blueprint
```lua
C_HousingBlueprint.CanExportTypeFromCurrentLocation(type: HousingBlueprintType) -> locationValid: bool
```
Flags: secret args only when untainted

#### C_HousingBlueprint.CanImportTypeFromCurrentLocation
> Returns true if the player's current location is a valid place to attempt to import a specific kind of blueprint
```lua
C_HousingBlueprint.CanImportTypeFromCurrentLocation(type: HousingBlueprintType) -> locationValid: bool
```
Flags: secret args only when untainted

#### C_HousingBlueprint.DeleteBlueprint
> Delete the specified owned blueprint; Listen for HousingBlueprintDeleteSuccess and HousingBlueprintDeleteFailure for results
```lua
C_HousingBlueprint.DeleteBlueprint(blueprintID: BigUInteger)
```
Flags: secret args only when untainted

#### C_HousingBlueprint.ExportBlueprint
> Saves out a new Blueprint of the specified type, using the specified name, if available, based on where the player is currently standing (see GetExportAvailability); Listen for HousingBlueprintExportSuccess and HousingBlueprintExportFailure for results
```lua
C_HousingBlueprint.ExportBlueprint(type: HousingBlueprintType, name: cstring)
```
Flags: secret args only when untainted

#### C_HousingBlueprint.ExportRoomBlueprint
> Saves out a new Blueprint of the specified room, using the specified name, if available (see GetExportAvailability); Listen for HousingBlueprintExportSuccess and HousingBlueprintExportFailure for results
```lua
C_HousingBlueprint.ExportRoomBlueprint(name: cstring, roomGUID: WOWGUID)
```
Flags: secret args only when untainted

#### C_HousingBlueprint.GetBlueprintHyperlink
```lua
C_HousingBlueprint.GetBlueprintHyperlink(blueprintShareCode: cstring) -> hyperLink: string
```
Flags: secret args only when untainted

#### C_HousingBlueprint.GetBlueprintTypeForCode
> Returns what type of Blueprint the specified code is for; Will return HousingBlueprintType.None if code is invalid; Does NOT check whether the shareCode actually matches up to a real valid Blueprint
```lua
C_HousingBlueprint.GetBlueprintTypeForCode(shareCode: cstring) -> type: HousingBlueprintType
```
Flags: secret args only when untainted

#### C_HousingBlueprint.GetExportAvailability
> Returns success if the player can currently export Blueprints, or a specific error type (ex: invalid location or permissions)
```lua
C_HousingBlueprint.GetExportAvailability() -> availability: HousingResult
```

#### C_HousingBlueprint.GetFeatureAvailability
> Returns success if Blueprints as a feature is currently enabled and available
```lua
C_HousingBlueprint.GetFeatureAvailability() -> blueprintsAvailability: HousingResult
```

#### C_HousingBlueprint.GetImportAvailability
> Returns success if the player can currently import Blueprints, or a specific error type (ex: invalid location or permissions)
```lua
C_HousingBlueprint.GetImportAvailability() -> availability: HousingResult
```

#### C_HousingBlueprint.ImportBlueprint
> Imports the specified blueprint, if available (see GetImportAvailability and CanImportTypeFromCurrentLocation); Listen for HousingBlueprintImportSuccess and HousingBlueprintImportFailure for results
```lua
C_HousingBlueprint.ImportBlueprint(shareCode: cstring)
```
Flags: secret args only when untainted

#### C_HousingBlueprint.IsShareCodeValid
> Returns true if the string matches the valid expected format for a Blueprint Share Code; Does NOT check whether the shareCode actually matches up to a real valid Blueprint
```lua
C_HousingBlueprint.IsShareCodeValid(shareCode: cstring) -> isValid: bool
```
Flags: secret args only when untainted

#### C_HousingBlueprint.RenameBlueprint
> Rename the specified owned blueprint to the specified name; Listen for HousingBlueprintRenameSuccess and HousingBlueprintRenameFailure for results
```lua
C_HousingBlueprint.RenameBlueprint(blueprintID: BigUInteger, newName: cstring)
```
Flags: secret args only when untainted

#### C_HousingBlueprint.RequestBlueprintCollection
> Request the full list of all of the player's Blueprints; This is async, either the HOUSING_BLUEPRINT_COLLECTION_RECEIVED or HOUSING_BLUEPRINT_COLLECTION_FAILURE event will eventually be fired as a result
```lua
C_HousingBlueprint.RequestBlueprintCollection()
```

#### C_HousingBlueprint.RequestBlueprintContents
> Request the full contents of a specific Blueprint, in context of the current owned plot or house (if any); This is async as content info includes dynamic data from the server, either the HOUSING_BLUEPRINT_CONTENTS_RECEIVED or HOUSING_BLUEPRINT_CONTENTS_FAILURE event will eventually be fired as a result; Calling this again before a prior request has finished will cancel the prior request
```lua
C_HousingBlueprint.RequestBlueprintContents(shareCode: cstring)
```
Flags: secret args only when untainted

#### C_HousingBlueprint.RequestBlueprintContentsForContext
> Request the full contents of a specific Blueprint, either in context of a specific owned House or plot, or explicitly outside of any specific context; Typically used to update missing requirement info from previously-retrieved contents; See RequestBlueprintContents for other notes
```lua
C_HousingBlueprint.RequestBlueprintContentsForContext(shareCode: cstring, optionalHouseGUID: WOWGUID?)
```
Flags: secret args only when untainted

#### C_HousingBlueprint.StartImportRoomBlueprint
> Start the process of importing a Room Blueprint. This will lead to Layout Mode being opened, so the player can then select an available door to attach the room to
```lua
C_HousingBlueprint.StartImportRoomBlueprint(shareCode: cstring)
```
Flags: secret args only when untainted

#### C_HousingBlueprint.UpdateBlueprintStringFromInput
```lua
C_HousingBlueprint.UpdateBlueprintStringFromInput(inputShareCode: cstring) -> updatedShareCode: string
```
Flags: secret args only when untainted

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `HOUSING_BLUEPRINTS_AVAILABILITY_CHANGED` |  | ✅ | ✅ |  |
| `HOUSING_BLUEPRINT_COLLECTION_FAILURE` | result | ✅ | ✅ |  |
| `HOUSING_BLUEPRINT_COLLECTION_RECEIVED` | collection | ✅ | ✅ |  |
| `HOUSING_BLUEPRINT_CONTENTS_FAILURE` | blueprintShareCode, result | ✅ | ✅ |  |
| `HOUSING_BLUEPRINT_CONTENTS_RECEIVED` | contentInfo | ✅ | ✅ |  |
| `HOUSING_BLUEPRINT_DELETE_FAILURE` | blueprintID, result | ✅ | ✅ |  |
| `HOUSING_BLUEPRINT_DELETE_SUCCESS` | blueprintID | ✅ | ✅ |  |
| `HOUSING_BLUEPRINT_EXPORT_FAILURE` | result | ✅ | ✅ |  |
| `HOUSING_BLUEPRINT_EXPORT_SUCCESS` | blueprintShareCode | ✅ | ✅ |  |
| `HOUSING_BLUEPRINT_IMPORT_FAILURE` | result | ✅ | ✅ |  |
| `HOUSING_BLUEPRINT_IMPORT_STARTED` |  | ✅ | ✅ |  |
| `HOUSING_BLUEPRINT_IMPORT_SUCCESS` |  | ✅ | ✅ |  |
| `HOUSING_BLUEPRINT_RENAME_FAILURE` | blueprintID, result | ✅ | ✅ |  |
| `HOUSING_BLUEPRINT_RENAME_SUCCESS` | blueprintID, name | ✅ | ✅ |  |

