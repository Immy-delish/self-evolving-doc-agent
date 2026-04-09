from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pathlib import Path


def hex_to_rgb(hex_color: str):
    hex_color = hex_color.lstrip("#")
    return RGBColor(
        int(hex_color[0:2], 16),
        int(hex_color[2:4], 16),
        int(hex_color[4:6], 16),
    )


def _set_text(frame, text: str, font_name: str, font_size: int, color_hex: str, bold=False):
    tf = frame.text_frame
    tf.clear()
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = text
    run.font.name = font_name
    run.font.size = Pt(font_size)
    run.font.color.rgb = hex_to_rgb(color_hex)
    run.font.bold = bold


def build_pptx(content: dict, brand: dict, output_path: Path):
    prs = Presentation()
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)

    primary = brand["colors"]["primary"]
    secondary = brand["colors"]["secondary"]
    bg_color = brand["colors"]["background"]
    heading_font = brand["fonts"]["heading"]
    body_font = brand["fonts"]["body"]
    h_size = brand["fonts"]["size_heading"]
    b_size = brand["fonts"]["size_body"]

    blank_layout = prs.slide_layouts[6]  # Blank layout

    for slide_data in content.get("slides", []):
        slide = prs.slides.add_slide(blank_layout)

        # White background
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = hex_to_rgb(bg_color)

        slide_type = slide_data.get("type", "content")

        if slide_type == "title":
            # Title bar
            title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(12), Inches(1.2))
            _set_text(title_box, slide_data.get("title", ""), heading_font, h_size, primary, bold=True)

            # Subtitle
            if slide_data.get("subtitle"):
                sub_box = slide.shapes.add_textbox(Inches(0.5), Inches(3.9), Inches(12), Inches(0.8))
                _set_text(sub_box, slide_data["subtitle"], body_font, b_size + 2, "555555")

            # Brand accent line
            line = slide.shapes.add_shape(1, Inches(0.5), Inches(4.9), Inches(4), Inches(0.05))
            line.fill.solid()
            line.fill.fore_color.rgb = hex_to_rgb(secondary)
            line.line.fill.background()

            # Company name bottom
            co_box = slide.shapes.add_textbox(Inches(0.5), Inches(6.5), Inches(6), Inches(0.5))
            _set_text(co_box, brand["company_name"], body_font, 10, "888888")

        elif slide_type == "content":
            # Slide title
            title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12), Inches(0.8))
            _set_text(title_box, slide_data.get("title", ""), heading_font, h_size - 6, primary, bold=True)

            # Accent line under title
            line = slide.shapes.add_shape(1, Inches(0.5), Inches(1.1), Inches(12.3), Inches(0.04))
            line.fill.solid()
            line.fill.fore_color.rgb = hex_to_rgb(secondary)
            line.line.fill.background()

            # Bullets
            bullets = slide_data.get("bullets", [])
            y_pos = 1.4
            for bullet in bullets[:4]:
                b_box = slide.shapes.add_textbox(Inches(0.7), Inches(y_pos), Inches(11.5), Inches(0.7))
                tf = b_box.text_frame
                tf.clear()
                p = tf.paragraphs[0]
                run = p.add_run()
                run.text = f"• {bullet}"
                run.font.name = body_font
                run.font.size = Pt(b_size + 1)
                run.font.color.rgb = hex_to_rgb(brand["colors"]["text"])
                y_pos += 0.9

            # Footer
            footer_box = slide.shapes.add_textbox(Inches(0.5), Inches(7.0), Inches(12), Inches(0.3))
            _set_text(footer_box, brand["footer_text"], body_font, 8, "AAAAAA")

        elif slide_type == "table":
            # Title
            title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12), Inches(0.7))
            _set_text(title_box, slide_data.get("title", ""), heading_font, h_size - 6, primary, bold=True)

            headers = slide_data.get("headers", [])
            rows = slide_data.get("rows", [])
            if headers:
                cols = len(headers)
                table = slide.shapes.add_table(
                    len(rows) + 1, cols,
                    Inches(0.5), Inches(1.3),
                    Inches(12.3), Inches(0.5 * (len(rows) + 1))
                ).table

                for ci, h in enumerate(headers):
                    cell = table.cell(0, ci)
                    cell.text = h
                    cell.fill.solid()
                    cell.fill.fore_color.rgb = hex_to_rgb(primary)
                    for para in cell.text_frame.paragraphs:
                        for run in para.runs:
                            run.font.bold = True
                            run.font.color.rgb = RGBColor(255, 255, 255)
                            run.font.name = body_font
                            run.font.size = Pt(b_size)

                for ri, row in enumerate(rows):
                    for ci, val in enumerate(row):
                        cell = table.cell(ri + 1, ci)
                        cell.text = str(val)
                        if ri % 2 == 0:
                            cell.fill.solid()
                            cell.fill.fore_color.rgb = RGBColor(235, 240, 250)
                        for para in cell.text_frame.paragraphs:
                            for run in para.runs:
                                run.font.name = body_font
                                run.font.size = Pt(b_size)

        elif slide_type == "closing":
            box = slide.shapes.add_textbox(Inches(2), Inches(2.5), Inches(9), Inches(1.5))
            _set_text(box, slide_data.get("title", "Thank You"), heading_font, h_size, primary, bold=True)

            if slide_data.get("contact"):
                c_box = slide.shapes.add_textbox(Inches(2), Inches(4.2), Inches(9), Inches(0.6))
                _set_text(c_box, slide_data["contact"], body_font, b_size + 2, secondary)

            # Brand line
            line = slide.shapes.add_shape(1, Inches(2), Inches(4.0), Inches(4), Inches(0.05))
            line.fill.solid()
            line.fill.fore_color.rgb = hex_to_rgb(secondary)
            line.line.fill.background()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(output_path))
    print(f"  [PPTX] Saved → {output_path}")
    return output_path
