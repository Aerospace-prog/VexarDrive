# Data Dictionary

## Trips reference

The supplied Trips reference contains 450 rows and these fields:

| Field | Meaning |
|---|---|
| Trip_ID | Trip identifier |
| Driver_ID | Driver identifier |
| Vehicle_ID | Vehicle identifier |
| Trip_Date | Trip date |
| Start_Time / End_Time | Trip start/end time |
| Duration_Min | Trip duration in minutes |
| Distance_KM | Trip distance |
| Avg_Speed_kmph | Trip average speed |
| Max_Speed_kmph | Trip maximum speed |
| Start_Latitude / Start_Longitude | Trip start GPS |
| End_Latitude / End_Longitude | Trip end GPS |

## Telemetry

| Field | Meaning |
|---|---|
| Trip_ID / Driver_ID / Vehicle_ID | Relational identifiers |
| Timestamp | Minute-level timestamp |
| Latitude / Longitude | GPS position |
| Speed_kmph | Instantaneous speed |
| Accel_X_g / Accel_Y_g / Accel_Z_g | 3-axis acceleration in g |
| Gyro_X_dps / Gyro_Y_dps / Gyro_Z_dps | 3-axis angular rate in degrees/second |
