from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from pathlib import Path
from datetime import datetime


def hex_to_rgb(hex_color: str):
    hex_color = hex_color.lstrip("#")
    return RGBColor(
        int(hex_color[0:2], 16),
        int(hex_color[2:4], 16),
        int(hex_color[4:6], 16),
    )


def build_docx(content: dict, brand: dict, output_path: Path):
    doc = Document()

    primary = brand["colors"]["primary"]
    body_font = brand["fonts"]["body"]
    heading_font = brand["fonts"]["heading"]
    h_size = brand["fonts"]["size_heading"]
    b_size = brand["fonts"]["size_body"]
    date_fmt = brand.get("preferred_date_format", "%B %d, %Y")

    # --- Page margins ---
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1.2)
        section.right_margin = Inches(1.2)

    # --- Header ---
    header = doc.sections[0].header
    header_para = header.paragraphs[0]
    header_para.text = f"{brand['company_name']}  |  {content.get('title', 'Document')}"
    header_para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for run in header_para.runs:
        run.font.name = heading_font
        run.font.size = Pt(9)
        run.font.color.rgb = hex_to_rgb(primary)

    # --- Footer ---
    footer = doc.sections[0].footer
    footer_para = footer.paragraphs[0]
    footer_para.text = f"{brand['footer_text']}  |  {datetime.now().strftime(date_fmt)}"
    footer_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in footer_para.runs:
        run.font.name = body_font
        run.font.size = Pt(8)
        run.font.color.rgb = RGBColor(170, 170, 170)

    # --- Document Title ---
    title_para = doc.add_paragraph()
    title_run = title_para.add_run(content.get("title", "Document"))
    title_run.font.name = heading_font
    title_run.font.size = Pt(h_size)
    title_run.font.color.rgb = hex_to_rgb(primary)
    title_run.font.bold = True
    title_para.alignment = WD_ALIGN_PARAGRAPH.LEFT
    doc.add_paragraph()  # Spacer

    # --- Sections ---
    for section_data in content.get("sections", []):
        sec_type = section_data.get("type", "text")

        if sec_type == "table":
            # Table section
            if section_data.get("heading"):
                h = doc.add_heading(section_data["heading"], level=2)
                for run in h.runs:
                    run.font.color.rgb = hex_to_rgb(primary)
                    run.font.name = heading_font

            headers = section_data.get("headers", [])
            rows = section_data.get("rows", [])
            if headers:
                table = doc.add_table(rows=1, cols=len(headers))
                table.style = "Table Grid"
                hdr_cells = table.rows[0].cells
                for i, h_text in enumerate(headers):
                    hdr_cells[i].text = h_text
                    run = hdr_cells[i].paragraphs[0].runs[0]
                    run.font.bold = True
                    run.font.name = body_font
                    run.font.color.rgb = RGBColor(255, 255, 255)
                    hdr_cells[i].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
                    # Cell shading
                    from docx.oxml.ns import qn
                    from docx.oxml import OxmlElement
                    tc = hdr_cells[i]._tc
                    tcPr = tc.get_or_add_tcPr()
                    shd = OxmlElement("w:shd")
                    shd.set(qn("w:val"), "clear")
                    shd.set(qn("w:color"), "auto")
                    shd.set(qn("w:fill"), primary)
                    tcPr.append(shd)

                for row in rows:
                    row_cells = table.add_row().cells
                    for i, val in enumerate(row):
                        row_cells[i].text = str(val)
                        for p in row_cells[i].paragraphs:
                            for r in p.runs:
                                r.font.name = body_font
                                r.font.size = Pt(b_size)
            doc.add_paragraph()

        elif sec_type == "bullet_list":
            if section_data.get("heading"):
                h = doc.add_heading(section_data["heading"], level=2)
                for run in h.runs:
                    run.font.color.rgb = hex_to_rgb(primary)
            for item in section_data.get("items", []):
                p = doc.add_paragraph(style="List Bullet")
                run = p.add_run(item)
                run.font.name = body_font
                run.font.size = Pt(b_size)
            doc.add_paragraph()

        else:
            # Normal text section with heading
            level = section_data.get("level", 1)
            if section_data.get("heading"):
                h = doc.add_heading(section_data["heading"], level=level)
                for run in h.runs:
                    run.font.color.rgb = hex_to_rgb(primary)
                    run.font.name = heading_font

            if section_data.get("content"):
                p = doc.add_paragraph()
                run = p.add_run(section_data["content"])
                run.font.name = body_font
                run.font.size = Pt(b_size)
                p.paragraph_format.space_after = Pt(6)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(output_path))
    print(f"  [DOCX] Saved → {output_path}")
    return output_path
