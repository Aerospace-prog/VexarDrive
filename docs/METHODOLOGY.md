# Methodology

## Driver Behaviour Risk

Analytical event thresholds:

- High-speed exposure: `Speed_kmph > 50`
- Harsh acceleration: `Accel_X_g > +0.50`
- Harsh braking: `Accel_X_g < -0.50`
- Harsh cornering: `abs(Accel_Y_g) > 0.30`

Event rates are calculated per 100 telemetry minutes.

Each rate is normalized to the fleet 95th percentile and capped at 100.

Weights:

- 30% high-speed
- 20% harsh acceleration
- 25% harsh braking
- 25% harsh cornering

Classification:

- Safe: `< 35`
- Watch: `35–<70`
- Risky: `>= 70`

## Vehicle Health Screening

Rows already classified as driver-behaviour events are excluded to reduce behavioural confounding.

Signals:

- Vertical acceleration anomaly: `abs(Accel_Z_g - 1.0) > 0.15`
- Yaw-rate anomaly: `abs(Gyro_Z_dps) > 15`

Score weights:

- 50% vertical anomaly rate
- 25% yaw anomaly rate
- 15% vertical p95 severity
- 10% yaw p95 severity

Flags:

- Normal: `<45`
- Watch: `45–<70`
- Priority: `>=70`

## Limitations

The supplied data does not include legal road speed limits, road class, traffic, weather, odometer, vehicle age, service history, fault codes or confirmed incident/maintenance outcomes. Therefore the scores should be used for relative screening and prioritization only.
