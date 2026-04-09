import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from pathlib import Path


def hex_fill(hex_color: str) -> PatternFill:
    return PatternFill(start_color=hex_color, end_color=hex_color, fill_type="solid")


def build_xlsx(content: dict, brand: dict, output_path: Path):
    wb = openpyxl.Workbook()
    wb.remove(wb.active)  # Remove default sheet

    primary = brand["colors"]["primary"]
    body_font_name = brand["fonts"]["body"]
    heading_font_name = brand["fonts"]["heading"]

    # Light tint of primary for alternating rows
    light_tint = "E8EEF7"

    for sheet_data in content.get("sheets", []):
        ws = wb.create_sheet(title=sheet_data.get("name", "Sheet")[:31])

        headers = sheet_data.get("headers", [])
        col_types = sheet_data.get("column_types", [])
        rows = sheet_data.get("rows", [])

        # --- Header row ---
        for ci, header in enumerate(headers, start=1):
            cell = ws.cell(row=1, column=ci, value=header)
            cell.font = Font(name=heading_font_name, bold=True, color="FFFFFF", size=11)
            cell.fill = hex_fill(primary)
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

        # --- Data rows ---
        for ri, row in enumerate(rows, start=2):
            is_even = (ri % 2 == 0)
            for ci, val in enumerate(row, start=1):
                cell = ws.cell(row=ri, column=ci, value=val)
                cell.font = Font(name=body_font_name, size=10)
                cell.alignment = Alignment(vertical="center")
                if is_even:
                    cell.fill = hex_fill(light_tint)

                # Apply column type formatting
                if ci - 1 < len(col_types):
                    col_type = col_types[ci - 1]
                    if col_type == "currency":
                        cell.number_format = '#,##0.00'
                    elif col_type == "percentage":
                        cell.number_format = '0.00%'
                    elif col_type == "date":
                        cell.number_format = 'YYYY-MM-DD'

        # --- Auto-fit column widths ---
        for ci in range(1, len(headers) + 1):
            col_letter = get_column_letter(ci)
            max_len = len(str(headers[ci - 1])) if ci <= len(headers) else 10
            for row in ws.iter_rows(min_col=ci, max_col=ci):
                for cell in row:
                    if cell.value:
                        max_len = max(max_len, len(str(cell.value)))
            ws.column_dimensions[col_letter].width = min(max_len + 4, 50)

        # --- Freeze header row ---
        ws.freeze_panes = "A2"

        # --- Thin border on header ---
        thin = Side(style="thin", color="CCCCCC")
        for ci in range(1, len(headers) + 1):
            cell = ws.cell(row=1, column=ci)
            cell.border = Border(bottom=thin)

    # --- Summary sheet (if multiple sheets) ---
    if len(content.get("sheets", [])) > 1:
        summary = wb.create_sheet(title="Summary", index=0)
        summary["A1"] = content.get("title", "Workbook Summary")
        summary["A1"].font = Font(name=heading_font_name, bold=True, size=14, color=primary)
        summary["A3"] = "Sheets in this workbook:"
        summary["A3"].font = Font(name=body_font_name, bold=True, size=11)
        for i, sheet_data in enumerate(content.get("sheets", []), start=4):
            summary[f"A{i}"] = f"• {sheet_data.get('name', 'Sheet')}"
            summary[f"A{i}"].font = Font(name=body_font_name, size=10)
        summary.column_dimensions["A"].width = 40

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(str(output_path))
    print(f"  [XLSX] Saved → {output_path}")
    return output_path
