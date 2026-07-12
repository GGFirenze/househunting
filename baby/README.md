# Baby Prep Checklist (UK)

UK-friendly baby checklist, ~115 items, split into **4 colour-coded priority tabs** (plus a hidden `Skip` tab you can unhide if curious).

## Files

- **`baby-checklist.xlsx`** — the workbook to use. Open in Excel, or upload to Google Sheets (**File → Import → Upload → Replace spreadsheet**).
- **`baby-checklist.csv`** — the flat single-table source of truth. Edit here and regenerate the xlsx if you want to reshuffle.
- **`build_xlsx.py`** — Python script that turns the CSV into the multi-tab workbook. Run with `python3 build_xlsx.py` (requires `pip install openpyxl`).

## Priority tabs

| Tab | Meaning | Items |
|---|---|---|
| 🔴 **Must-have** | Buy before baby arrives. Non-negotiable. | 49 |
| 🟠 **Recommended** | Most parents use it and are glad they did. | 34 |
| 🟡 **Nice-to-have** | Useful but not urgent — depends on lifestyle. | 22 |
| 🟢 **Wait & see** | Buy only after seeing baby's real needs. | 4 |
| ⚪ Skip (hidden) | Often overrated — save the money. | 6 |

Each tab is alphabetised by Category → Item. A `Status` dropdown per row tracks: `To buy`, `Registered`, `Bought`, `Gifted`, `Skip`, `Wait & see`, `To do`, `To buy (season)`.

## Notes

- Prices are indicative UK ranges (2025), not gospel.
- Items assume a UK/NHS context (Calpol, John Lewis, ISOFIX, socket-cover advice, Child Benefit / birth registration).
- If you add new items directly in Google Sheets, put them in the right priority tab. If you'd rather manage from one source list, edit `baby-checklist.csv` and re-run the script — Sheets is one-way after import.

## Import into Google Sheets

1. [sheets.new](https://sheets.new)
2. **File → Import → Upload** → drag `baby-checklist.xlsx`
3. Import location → **Replace spreadsheet** → **Import**.
4. Tab colours, formatting, dropdowns and hidden sheets carry over.
5. **Share** with your partner as **Editor**.
