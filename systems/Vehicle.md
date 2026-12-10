# Vehicle (`C_Vehicle`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `PLAYER_GAINS_VEHICLE_DATA` | unitTarget, vehicleUIIndicatorID | ✅ | ✅ |  |
| `PLAYER_LOSES_VEHICLE_DATA` | unitTarget | ✅ | ✅ |  |
| `UNIT_ENTERED_VEHICLE` | unitTarget, showVehicleFrame, isControlSeat, vehicleUIIndicatorID, vehicleGUID, mayChooseExit, hasPitch | ✅ | ✅ |  |
| `UNIT_ENTERING_VEHICLE` | unitTarget, showVehicleFrame, isControlSeat, vehicleUIIndicatorID, vehicleGUID, mayChooseExit, hasPitch | ✅ | ✅ |  |
| `UNIT_EXITED_VEHICLE` | unitTarget | ✅ | ✅ |  |
| `UNIT_EXITING_VEHICLE` | unitTarget | ✅ | ✅ |  |
| `VEHICLE_ANGLE_SHOW` | shouldShow | ✅ | ✅ |  |
| `VEHICLE_PASSENGERS_CHANGED` |  | ✅ | ✅ |  |
| `VEHICLE_POWER_SHOW` | shouldShow | ✅ | ✅ |  |
| `VEHICLE_UPDATE` |  | ✅ | ✅ |  |

