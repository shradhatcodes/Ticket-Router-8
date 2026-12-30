
from pathlib import Path
import pandas as pd

from evidently import Report
from evidently.presets import DataDriftPreset

ROOT = Path(__file__).resolve().parents[1]

REFERENCE_DATA = ROOT / "data/processed/train.csv"
CURRENT_DATA = ROOT / "data/processed/test.csv"
REPORT_DIR = ROOT / "reports"
REPORT_FILE = REPORT_DIR / "data_drift_report.html"


def main():
    reference = pd.read_csv(REFERENCE_DATA)
    current = pd.read_csv(CURRENT_DATA)

    # Monitor the ticket text and target queue distribution.
    columns = ["text", "queue"]
    reference = reference[columns]
    current = current[columns]

    report = Report([
        DataDriftPreset()
    ])

    result = report.run(
        reference_data=reference,
        current_data=current
    )

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    result.save_html(str(REPORT_FILE))

    print("Data drift report generated successfully.")
    print("Report location:", REPORT_FILE)


if __name__ == "__main__":
    main()
