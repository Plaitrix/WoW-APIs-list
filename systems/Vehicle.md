# Vehicle (`C_Vehicle`)

- **Retail:** ✅ in Retail 12.1.7 (build 71401)
- **Forever:** ✅ yes (system listed by `/api` in Forever)

## Events

| Event | Payload | Notes |
|---|---|---|
| `PLAYER_GAINS_VEHICLE_DATA` | unitTarget, vehicleUIIndicatorID |  |
| `PLAYER_LOSES_VEHICLE_DATA` | unitTarget |  |
| `UNIT_ENTERED_VEHICLE` | unitTarget, showVehicleFrame, isControlSeat, vehicleUIIndicatorID, vehicleGUID, mayChooseExit, hasPitch |  |
| `UNIT_ENTERING_VEHICLE` | unitTarget, showVehicleFrame, isControlSeat, vehicleUIIndicatorID, vehicleGUID, mayChooseExit, hasPitch |  |
| `UNIT_EXITED_VEHICLE` | unitTarget |  |
| `UNIT_EXITING_VEHICLE` | unitTarget |  |
| `VEHICLE_ANGLE_SHOW` | shouldShow |  |
| `VEHICLE_PASSENGERS_CHANGED` |  |  |
| `VEHICLE_POWER_SHOW` | shouldShow |  |
| `VEHICLE_UPDATE` |  |  |

