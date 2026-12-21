"""Extract province/territory and NL health-region series from CIHI Table 1.

Usage: python scripts/extract_alc_indicator.py downloaded_workbook.xlsx
The official workbook's row labels and missing values are retained.
"""
import argparse
import csv
import hashlib
from pathlib import Path
import openpyxl

FIELDS = ("source_row", "reporting_level", "jurisdiction", "province_territory",
          "trend_note", "fiscal_year", "alc_percent")

def extract(workbook_path, output_path):
    wb = openpyxl.load_workbook(workbook_path, read_only=True, data_only=True)
    sheet = wb["Table 1"]
    header = next(sheet.iter_rows(min_row=2, max_row=2, max_col=12, values_only=True))
    assert header[1] == "Reporting level" and header[10:12] == ("Time frame", "Percent")
    result = []
    for i, row in enumerate(sheet.iter_rows(min_row=3, max_col=12, values_only=True), start=3):
        level, jurisdiction, province, trend, scale, year, percent = (
            row[1], row[2], row[6], row[8], row[9], row[10], row[11]
        )
        if scale != "Fiscal year":
            continue
        if level != "Province/territory" and not (
            level == "Health region" and province == "Newfoundland and Labrador"
        ):
            continue
        if isinstance(percent, (int, float)):
            assert 0 <= percent <= 100
        elif percent not in (None, "–", "-"):
            raise ValueError(f"Unrecognized result in source row {i}: {percent}")
        result.append((i, level, jurisdiction, province, trend, year, percent))
    wb.close()
    assert len(result) == len({(r[1], r[2], r[5]) for r in result})
    assert result
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as fp:
        writer = csv.writer(fp, lineterminator="\n")
        writer.writerow(FIELDS)
        writer.writerows(result)
    print(f"Extracted {len(result)} records: {output_path}")
    print("Input SHA256:", hashlib.sha256(workbook_path.read_bytes()).hexdigest())

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[1] / "data/processed/alc_indicator_province_nl_zones.csv")
    args = parser.parse_args()
    extract(args.workbook, args.output)
