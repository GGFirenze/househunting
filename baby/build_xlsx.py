"""Build baby-checklist.xlsx from baby-checklist.csv.

Produces one workbook with 4 priority tabs (Must-have / Recommended /
Nice-to-have / Wait & see), each colour-coded and sorted by Category then Item.
Items with Urgency = "Skip" go into a hidden 5th tab so they're not lost but
also not in the way.
"""

import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

HERE = Path(__file__).parent
SRC = HERE / "baby-checklist.csv"
OUT = HERE / "baby-checklist.xlsx"

PRIORITIES = [
    # (urgency value in CSV, sheet title, tab colour, header fill, row zebra fill)
    ("Must-have",    "🔴 Must-have",    "C0392B", "F4CCCC", "FBE5E5"),
    ("Recommended",  "🟠 Recommended",  "D68910", "FCE5CD", "FDF2E4"),
    ("Nice-to-have", "🟡 Nice-to-have", "D4AC0D", "FFF2CC", "FFF8E1"),
    ("Wait & see",   "🟢 Wait & see",   "1E8449", "D9EAD3", "ECF4E6"),
    ("Skip",         "⚪ Skip",          "7F7F7F", "EFEFEF", "F7F7F7"),
]

HEADERS = ["Category", "Item", "Urgency", "Qty", "Age range",
           "Notes", "Approx price (£)", "Status"]

STATUS_VALUES = ["To buy", "Registered", "Bought", "Gifted",
                 "Skip", "Wait & see", "To do", "To buy (season)"]


def load_rows():
    with SRC.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def style_sheet(ws, header_fill_hex, zebra_fill_hex, rows):
    thin = Side(style="thin", color="D0D7DE")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    header_fill = PatternFill("solid", fgColor=header_fill_hex)
    zebra_fill = PatternFill("solid", fgColor=zebra_fill_hex)

    for col_idx, name in enumerate(HEADERS, start=1):
        c = ws.cell(row=1, column=col_idx, value=name)
        c.font = Font(bold=True, size=11)
        c.fill = header_fill
        c.alignment = Alignment(horizontal="left", vertical="center")
        c.border = border

    for r_idx, row in enumerate(rows, start=2):
        for c_idx, key in enumerate(HEADERS, start=1):
            v = row.get(key, "")
            c = ws.cell(row=r_idx, column=c_idx, value=v)
            c.alignment = Alignment(vertical="top", wrap_text=(key in ("Notes", "Item")))
            c.border = border
            if r_idx % 2 == 0:
                c.fill = zebra_fill

    ws.freeze_panes = "A2"
    ws.sheet_view.showGridLines = False
    ws.row_dimensions[1].height = 26

    widths = {
        "Category": 14,
        "Item": 44,
        "Urgency": 14,
        "Qty": 10,
        "Age range": 14,
        "Notes": 46,
        "Approx price (£)": 18,
        "Status": 16,
    }
    for i, h in enumerate(HEADERS, start=1):
        ws.column_dimensions[get_column_letter(i)].width = widths.get(h, 16)

    if rows:
        table_ref = f"A1:{get_column_letter(len(HEADERS))}{len(rows) + 1}"
        table_name = f"tbl_{ws.title.encode('ascii', 'ignore').decode() or 'skip'}".replace(" ", "_").replace("-", "_")
        if not table_name.replace("_", "").isalnum() or not table_name:
            table_name = f"tbl_{id(ws)}"
        tbl = Table(displayName=table_name, ref=table_ref)
        tbl.tableStyleInfo = TableStyleInfo(
            name="TableStyleLight1",
            showRowStripes=False,
        )
        try:
            ws.add_table(tbl)
        except Exception:
            pass

    from openpyxl.worksheet.datavalidation import DataValidation

    dv = DataValidation(
        type="list",
        formula1='"' + ",".join(STATUS_VALUES) + '"',
        allow_blank=True,
        showDropDown=False,
    )
    dv.add(f"H2:H{max(2, len(rows) + 1)}")
    ws.add_data_validation(dv)


def build_readme_sheet(wb, counts_by_priority):
    ws = wb.create_sheet(title="ℹ️ How to use", index=0)
    ws.sheet_properties.tabColor = "5DADE2"
    ws.sheet_view.showGridLines = False

    ws["A1"] = "Baby Prep Checklist"
    ws["A1"].font = Font(bold=True, size=18)
    ws["A2"] = "UK-friendly. Items split into 4 priority tabs (+ Skip). Alphabetised by Category → Item."
    ws["A2"].font = Font(italic=True, color="6C757D")
    ws.row_dimensions[1].height = 26

    ws["A4"] = "Priority"
    ws["B4"] = "Meaning"
    ws["C4"] = "Items"
    for col in ("A4", "B4", "C4"):
        ws[col].font = Font(bold=True)
        ws[col].fill = PatternFill("solid", fgColor="E9ECEF")

    meanings = [
        ("🔴 Must-have",    "Buy before baby arrives. Non-negotiable."),
        ("🟠 Recommended",  "Most parents use it and are glad they did."),
        ("🟡 Nice-to-have", "Useful but not urgent — depends on lifestyle."),
        ("🟢 Wait & see",   "Buy only after seeing baby's real needs."),
        ("⚪ Skip",          "Often overrated — save the money."),
    ]
    for i, (label, meaning) in enumerate(meanings, start=5):
        ws.cell(row=i, column=1, value=label).font = Font(bold=True)
        ws.cell(row=i, column=2, value=meaning)
        # count by matching the raw priority key
        key = label.split(" ", 1)[1] if " " in label else label
        ws.cell(row=i, column=3, value=counts_by_priority.get(key, 0))

    ws["A11"] = "Status values"
    ws["A11"].font = Font(bold=True, size=13)
    for i, v in enumerate(STATUS_VALUES, start=12):
        ws.cell(row=i, column=1, value=v)

    ws["A21"] = "Tips"
    ws["A21"].font = Font(bold=True, size=13)
    tips = [
        "• Change the Status dropdown as you shop.",
        "• Add rows freely — the priority tabs are just filtered views of the master data;",
        "  if you add an item, put it in the right priority tab directly.",
        "• Open in Google Sheets: File → Import → Upload → Replace spreadsheet.",
        "• Prices are indicative UK ranges (2025). Not gospel.",
    ]
    for i, t in enumerate(tips, start=22):
        ws.cell(row=i, column=1, value=t)

    ws.column_dimensions["A"].width = 30
    ws.column_dimensions["B"].width = 60
    ws.column_dimensions["C"].width = 10


def main():
    rows = load_rows()
    for r in rows:
        r["Category"] = r["Category"].strip()
        r["Item"] = r["Item"].strip()

    wb = Workbook()
    default = wb.active
    wb.remove(default)

    counts = {}
    for urgency, title, tab_color, header_fill, zebra_fill in PRIORITIES:
        subset = [r for r in rows if r["Urgency"] == urgency]
        subset.sort(key=lambda r: (r["Category"].lower(), r["Item"].lower()))
        counts[urgency] = len(subset)

        ws = wb.create_sheet(title=title)
        ws.sheet_properties.tabColor = tab_color
        style_sheet(ws, header_fill, zebra_fill, subset)
        if urgency == "Skip":
            ws.sheet_state = "hidden"

    build_readme_sheet(wb, counts)

    wb.active = 0
    wb.save(OUT)
    print(f"Wrote {OUT} ({sum(counts.values())} items across {len(counts)} tabs)")


if __name__ == "__main__":
    main()
