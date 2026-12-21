# Data

`raw/alc_historical.csv` transcribes all available numeric values in CIHI's historical Figure 5 for 2019–20 and 2023–24, including the reported Canada aggregate. Source: [Health System Context Series — Newfoundland and Labrador, November 2025](https://www.cihi.ca/sites/default/files/document/health-system-context-series-long-term-care-nl-report-en.pdf#page=5). Quebec and unavailable historical Nunavut values are absent. This is not the latest release; confirm reporting coverage and refresh from the indicator download before finalizing. Store newly downloaded original public data under raw/ and derived tables under processed/. Do not use patient records.

## Current indicator extract

- Source: CIHI [indicator landing page](https://www.cihi.ca/en/indicators/patient-days-in-alternate-level-of-care-percentage) and [official workbook](https://www.cihi.ca/sites/default/files/document/data-file/816-patient-days-in-alternate-level-of-care-percentage-data-table-en.xlsx).
- Workbook Instructions: creation 2026-08-27; retrieved 2026-12-21. Landing page reports September 2026 update.
- Workbook SHA256: `be513acf9e0d469ffe59d22593789828c90095a23f1462e122eb0f3abc44fbe5`.
- Table 1, rows 3 onward; filtered to fiscal-year province/territory rows (60) and NL health-region rows (25). Output retains original source row, geography, trend note, fiscal label and percentage.
- Reproduce: download workbook from link above, then run `python scripts/extract_alc_indicator.py path/to/workbook.xlsx`. The project stores the selected public aggregate data, not the full original workbook.
- Latest fiscal year 2025–2026: NL 23.2%; Central 38.6%, Western 34.6%, Labrador–Grenfell 26.0%, Eastern–Rural 22.5%, Eastern–Urban 11.2%.
- Do not average provincial values into a national measure. No national aggregate in this workbook; Quebec excluded. The current workbook's 2023–24 NL result (23.7%) differs from the historical context report (24.3%); preserve the separate vintages. Do not attribute discrepancy to a specific methodological change without verification. CIHI cautions that ALC service and patient mix vary and the indicator is not intended for direct performance comparison.
