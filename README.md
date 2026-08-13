# VexarDrive × Polaris — Data Scientist Intern Assessment

## Fleet Intelligence: Driver Behaviour Risk + Vehicle Health Screening

This repository is a complete, reproducible submission package built from the supplied Trips reference and telemetry dataset.

### Dataset used

- **Trips:** 450 rows
- **Drivers:** 30
- **Vehicles:** 30
- **Telemetry:** 12,987 one-minute records
- **Telemetry period:** 2026-07-31 → 2026-08-06

### Key outcomes

- Driver risk ranking across the fleet
- High-speed, harsh acceleration, harsh braking and harsh cornering event counts
- Vehicle health screening after removing clear driver-event rows
- Interactive dashboard
- Excel analysis workbook
- Technical report
- Reproducible Python analysis

## Repository structure

```text
vexardrive-polaris-assessment/
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
│
├── data/
│   ├── raw/
│   │   └── VEXAR_Fleet_Dataset_CANDIDATE_VERSION.csv
│   └── reference/
│       └── trips_reference_supplied.md
│
├── src/
│   └── vexardrive_analysis.py
│
├── scripts/
│   └── run_analysis.py
│
├── notebooks/
│   └── 01_vexardrive_analysis.ipynb
│
├── outputs/
│   ├── csv/
│   │   ├── driver_risk_scores.csv
│   │   ├── vehicle_health_scores.csv
│   │   ├── trip_event_summary.csv
│   │   └── risk_event_points.csv
│   └── excel/
│       └── VexarDrive_Analysis_Workbook.xlsx
│
├── dashboard/
│   └── index.html
│
├── assets/
│   ├── driver_risk.png
│   ├── vehicle_health.png
│   └── event_volume.png
│
├── reports/
│   └── VexarDrive_Technical_Report.pdf
│
└── docs/
    ├── DATA_DICTIONARY.md
    └── METHODOLOGY.md
```

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/run_analysis.py
```

Open `dashboard/index.html` in a browser to view the interactive dashboard.

## Important data-sharing note

The provided candidate dataset is included in this complete archive for reproducibility. **Before pushing to a public GitHub repository, confirm that the assessment rules permit publishing the raw data.** If not, keep the raw file locally and rely on the included code, report, dashboard and aggregated outputs.

The `.gitignore` is configured to make it easy to exclude raw/private data if required.

## Submission checklist

The Google Form shown in the assignment asks for:

1. Name
2. Official Mail ID
3. GitHub repository link
4. Drive link containing:
   - Technical Report
   - Dashboard images if not hosted
5. Dashboard link if hosted
6. Declaration

Use the `docs/SUBMISSION_CHECKLIST.md` file while submitting.

## Interpretation

The risk thresholds are analytical assumptions for this assessment. A high Driver Risk Score is not a legal speeding determination, and a Priority Vehicle Health Score is not proof of mechanical failure. Further context and labelled outcomes are required for production deployment.
