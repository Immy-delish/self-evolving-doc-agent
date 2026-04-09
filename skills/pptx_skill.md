# PPTX SKILL â€” Presentation Generation Instructions
version: 1
last_updated: initial

## Purpose
Generate PowerPoint presentations that are brand-consistent and visually structured.

## Rules
- Always start with a title slide containing company name and tagline
- Use brand primary color for all slide title text
- Use brand secondary color for accent elements and dividers
- Each slide should have ONE main idea â€” no information overload
- Bullet points: maximum 4 per slide
- Always end with a "Thank You / Contact" slide
- Do not use clip art or generic stock references
- Tables should use alternating row colors: primary color (light tint) and white

## Output JSON Format
Return a JSON object like:
{
  "title": "Presentation Title",
  "slides": [
    {
      "type": "title",
      "title": "...",
      "subtitle": "..."
    },
    {
      "type": "content",
      "title": "Slide Title",
      "bullets": ["Point 1", "Point 2"]
    },
    {
      "type": "table",
      "title": "Slide Title",
      "headers": ["Col1", "Col2"],
      "rows": [["a", "b"]]
    },
    {
      "type": "closing",
      "title": "Thank You",
      "contact": "info@company.com"
    }
  ]
}

## Improvement Log
(The self-improvement loop appends lessons here after each run)

- Add color hex codes to content JSON fields (e.g., 'title_text_color': '#003366') for slide titles and key elements.
- Include table row coloring logic in the table JSON structure (e.g., 'row_colors': ['#f0f9ff', 'FFFFFF']) to enforce alternating colors.
- Mandate inclusion of 'Confidential – Acme Corp' footer text on every slide or explicitly in the closing slide format.
- Require financial projections to use specific numerical values instead of placeholders in all output.
- Standardize domain formatting to match brand assets (e.g., 'info@acme-corp.com' if that’s the official domain).
- Add a requirement for content slides to explicitly state the 'one main idea' in the title and ensure all bullets align with that focus.