"""
VexarDrive Fleet Analysis
Reproducible entry point.

Usage:
    python scripts/run_analysis.py
"""

from pathlib import Path
import re
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "data/raw/VEXAR_Fleet_Dataset_CANDIDATE_VERSION.csv"
TRIPS = ROOT / "data/reference/trips_reference_supplied.md"
OUT = ROOT / "outputs/csv"
OUT.mkdir(parents=True, exist_ok=True)

telemetry = pd.read_csv(CSV, skiprows=2)
telemetry["Timestamp"] = pd.to_datetime(telemetry["Timestamp"])

lines = TRIPS.read_text(encoding="utf-8").splitlines()
rows = []
for line in lines:
    if re.match(r"^\|\s*T\d{5}\s+\|", line):
        vals = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(vals) == 14:
            rows.append(vals)

cols = ["Trip_ID","Driver_ID","Vehicle_ID","Trip_Date","Start_Time","End_Time",
        "Duration_Min","Distance_KM","Avg_Speed_kmph","Max_Speed_kmph",
        "Start_Latitude","Start_Longitude","End_Latitude","End_Longitude"]
trips = pd.DataFrame(rows, columns=cols)
trips["Trip_Date"] = pd.to_datetime(trips["Trip_Date"])
for c in cols[6:]:
    trips[c] = pd.to_numeric(trips[c])

d = telemetry.copy()
d["high_speed_event"] = d["Speed_kmph"] > 50
d["harsh_accel_event"] = d["Accel_X_g"] > 0.50
d["harsh_brake_event"] = d["Accel_X_g"] < -0.50
d["harsh_corner_event"] = d["Accel_Y_g"].abs() > 0.30
d["driver_event"] = d[["high_speed_event","harsh_accel_event",
                        "harsh_brake_event","harsh_corner_event"]].any(axis=1)

driver = d.groupby("Driver_ID").agg(
    telemetry_minutes=("Trip_ID","size"),
    trips=("Trip_ID","nunique"),
    avg_speed_kmph=("Speed_kmph","mean"),
    max_speed_kmph=("Speed_kmph","max"),
    high_speed_events=("high_speed_event","sum"),
    harsh_accel_events=("harsh_accel_event","sum"),
    harsh_brake_events=("harsh_brake_event","sum"),
    harsh_corner_events=("harsh_corner_event","sum"),
).reset_index()

for event in ["high_speed","harsh_accel","harsh_brake","harsh_corner"]:
    driver[f"{event}_rate_per_100min"] = (
        driver[f"{event}_events"] / driver["telemetry_minutes"] * 100
    )

weights = {
    "high_speed_rate_per_100min": .30,
    "harsh_accel_rate_per_100min": .20,
    "harsh_brake_rate_per_100min": .25,
    "harsh_corner_rate_per_100min": .25,
}
for c,w in weights.items():
    driver[c+"_normalized"] = np.clip(
        driver[c] / driver[c].quantile(.95), 0, 1
    ) * 100
    driver[c+"_weighted"] = driver[c+"_normalized"] * w

driver["Driver_Risk_Score"] = sum(
    driver[c+"_weighted"] for c in weights
)
driver["Risk_Level"] = pd.cut(
    driver["Driver_Risk_Score"],
    [-np.inf,35,70,np.inf],
    labels=["Safe","Watch","Risky"],
    right=False
)
driver.sort_values("Driver_Risk_Score", ascending=False).to_csv(
    OUT/"driver_risk_scores.csv", index=False
)

health = d.loc[~d["driver_event"]].copy()
health["vertical_deviation_g"] = (health["Accel_Z_g"] - 1.0).abs()
health["vertical_anomaly"] = health["vertical_deviation_g"] > .15
health["yaw_anomaly"] = health["Gyro_Z_dps"].abs() > 15

vehicle = health.groupby("Vehicle_ID").agg(
    clean_telemetry_minutes=("Trip_ID","size"),
    clean_trips=("Trip_ID","nunique"),
    vertical_anomaly_rate=("vertical_anomaly","mean"),
    yaw_anomaly_rate=("yaw_anomaly","mean"),
    vertical_deviation_p95_g=("vertical_deviation_g",lambda x:x.quantile(.95)),
    yaw_abs_p95_dps=("Gyro_Z_dps",lambda x:x.abs().quantile(.95)),
).reset_index()

for c in ["vertical_anomaly_rate","yaw_anomaly_rate",
          "vertical_deviation_p95_g","yaw_abs_p95_dps"]:
    vehicle[c+"_normalized"] = np.clip(
        vehicle[c]/vehicle[c].quantile(.95), 0, 1
    )

vehicle["Vehicle_Health_Risk_Score"] = 100 * (
    .50*vehicle["vertical_anomaly_rate_normalized"] +
    .25*vehicle["yaw_anomaly_rate_normalized"] +
    .15*vehicle["vertical_deviation_p95_g_normalized"] +
    .10*vehicle["yaw_abs_p95_dps_normalized"]
)
vehicle["Maintenance_Flag"] = pd.cut(
    vehicle["Vehicle_Health_Risk_Score"],
    [-np.inf,45,70,np.inf],
    labels=["Normal","Watch","Priority"],
    right=False
)
vehicle.sort_values("Vehicle_Health_Risk_Score", ascending=False).to_csv(
    OUT/"vehicle_health_scores.csv", index=False
)

print("Analysis complete.")
