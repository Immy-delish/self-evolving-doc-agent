# DOCX SKILL — Word Document Generation Instructions
version: 1
last_updated: initial

## Purpose
Generate professional Word documents with consistent brand formatting.

## Rules
- Always include a document header with company name and document title
- Use Heading 1 for major sections, Heading 2 for subsections
- Body text: clean paragraphs, no unnecessary bullet abuse
- Use brand primary color for all headings
- Footer on every page: company name + page number
- Executive summary section always comes first (for reports/memos)
- Dates must follow the brand date format
- Tone must match brand tone setting exactly

## Output JSON Format
{
  "title": "Document Title",
  "doc_type": "report|memo|proposal|letter",
  "sections": [
    {
      "heading": "Section Title",
      "level": 1,
      "content": "Paragraph text here..."
    },
    {
      "heading": "Subsection",
      "level": 2,
      "content": "More text..."
    },
    {
      "type": "table",
      "heading": "Table Title",
      "headers": ["Col1", "Col2"],
      "rows": [["val1", "val2"]]
    },
    {
      "type": "bullet_list",
      "heading": "List Title",
      "items": ["Item 1", "Item 2"]
    }
  ]
}

## Improvement Log
(The self-improvement loop appends lessons here after each run)
