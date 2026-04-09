# XLSX SKILL — Spreadsheet Generation Instructions
version: 1
last_updated: initial

## Purpose
Generate Excel spreadsheets that are brand-styled and data-ready.

## Rules
- Header row always uses brand primary color with white bold text
- Alternate data rows: light tint of primary color and white
- Always freeze the header row
- Currency columns: format as #,##0.00
- Percentage columns: format as 0.00%
- Date columns: use brand date format
- Always include a "Summary" sheet if there are multiple data sheets
- Column widths must be auto-fitted to content
- No empty sheets

## Output JSON Format
{
  "title": "Spreadsheet Title",
  "sheets": [
    {
      "name": "Sheet Name",
      "headers": ["Col1", "Col2", "Col3"],
      "column_types": ["text", "currency", "date"],
      "rows": [
        ["Value", 1000.00, "2024-01-01"]
      ]
    }
  ]
}

## Improvement Log
(The self-improvement loop appends lessons here after each run)
