from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm, mm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, HRFlowable,
    Table, TableStyle, KeepTogether
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from io import BytesIO


# Color palettes per template
TEMPLATES = {
    "modern": {
        "primary": colors.HexColor("#1a1a2e"),
        "accent": colors.HexColor("#4f46e5"),
        "secondary": colors.HexColor("#6b7280"),
        "light": colors.HexColor("#f3f4f6"),
        "divider": colors.HexColor("#e5e7eb"),
    },
    "classic": {
        "primary": colors.HexColor("#1c1c1c"),
        "accent": colors.HexColor("#b45309"),
        "secondary": colors.HexColor("#555555"),
        "light": colors.HexColor("#fafafa"),
        "divider": colors.HexColor("#cccccc"),
    },
    "minimal": {
        "primary": colors.HexColor("#111827"),
        "accent": colors.HexColor("#059669"),
        "secondary": colors.HexColor("#6b7280"),
        "light": colors.HexColor("#f9fafb"),
        "divider": colors.HexColor("#d1d5db"),
    },
}


def build_styles(palette):
    styles = getSampleStyleSheet()

    name_style = ParagraphStyle(
        "Name",
        fontName="Helvetica-Bold",
        fontSize=26,
        textColor=palette["primary"],
        spaceAfter=2,
        leading=30,
    )
    contact_style = ParagraphStyle(
        "Contact",
        fontName="Helvetica",
        fontSize=9,
        textColor=palette["secondary"],
        spaceAfter=2,
        leading=13,
    )
    section_header_style = ParagraphStyle(
        "SectionHeader",
        fontName="Helvetica-Bold",
        fontSize=11,
        textColor=palette["accent"],
        spaceBefore=10,
        spaceAfter=3,
        leading=14,
        textTransform="uppercase",
    )
    job_title_style = ParagraphStyle(
        "JobTitle",
        fontName="Helvetica-Bold",
        fontSize=10,
        textColor=palette["primary"],
        spaceAfter=1,
        leading=13,
    )
    company_style = ParagraphStyle(
        "Company",
        fontName="Helvetica",
        fontSize=9.5,
        textColor=palette["accent"],
        spaceAfter=1,
        leading=12,
    )
    date_style = ParagraphStyle(
        "Date",
        fontName="Helvetica-Oblique",
        fontSize=9,
        textColor=palette["secondary"],
        alignment=TA_RIGHT,
        leading=12,
    )
    body_style = ParagraphStyle(
        "Body",
        fontName="Helvetica",
        fontSize=9,
        textColor=palette["primary"],
        spaceAfter=4,
        leading=13,
    )
    summary_style = ParagraphStyle(
        "Summary",
        fontName="Helvetica",
        fontSize=9.5,
        textColor=palette["primary"],
        spaceAfter=6,
        leading=14,
    )
    skill_style = ParagraphStyle(
        "Skill",
        fontName="Helvetica",
        fontSize=9,
        textColor=palette["primary"],
        leading=12,
    )

    return {
        "name": name_style,
        "contact": contact_style,
        "section_header": section_header_style,
        "job_title": job_title_style,
        "company": company_style,
        "date": date_style,
        "body": body_style,
        "summary": summary_style,
        "skill": skill_style,
    }


def section_divider(palette):
    return HRFlowable(
        width="100%",
        thickness=1,
        color=palette["divider"],
        spaceAfter=4,
    )


def accent_divider(palette):
    return HRFlowable(
        width="100%",
        thickness=2,
        color=palette["accent"],
        spaceAfter=6,
    )


def generate_resume_pdf(resume_data: dict) -> bytes:
    template_name = resume_data.get("template", "modern")
    palette = TEMPLATES.get(template_name, TEMPLATES["modern"])
    st = build_styles(palette)

    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=1.8 * cm,
        leftMargin=1.8 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.5 * cm,
    )

    story = []

    # ── Header ──────────────────────────────────────────────────────────────
    story.append(Paragraph(resume_data.get("full_name", ""), st["name"]))

    # Contact line
    contact_parts = []
    for field in ["email", "phone", "location"]:
        val = resume_data.get(field, "")
        if val:
            contact_parts.append(val)
    for field in ["linkedin", "website"]:
        val = resume_data.get(field, "")
        if val:
            contact_parts.append(val)
    if contact_parts:
        story.append(Paragraph("  |  ".join(contact_parts), st["contact"]))

    story.append(accent_divider(palette))

    # ── Summary ──────────────────────────────────────────────────────────────
    summary = resume_data.get("summary", "")
    if summary:
        story.append(Paragraph("Professional Summary", st["section_header"]))
        story.append(section_divider(palette))
        story.append(Paragraph(summary, st["summary"]))
        story.append(Spacer(1, 4))

    # ── Experience ───────────────────────────────────────────────────────────
    experience = resume_data.get("experience", [])
    if experience:
        story.append(Paragraph("Experience", st["section_header"]))
        story.append(section_divider(palette))
        for job in experience:
            date_str = f"{job.get('start_date', '')} – {job.get('end_date', 'Present')}"
            loc = job.get("location", "")
            right_text = f"{date_str}"
            if loc:
                right_text = f"{loc}   |   {date_str}"

            header_table = Table(
                [[
                    Paragraph(job.get("position", ""), st["job_title"]),
                    Paragraph(right_text, st["date"]),
                ]],
                colWidths=["70%", "30%"],
            )
            header_table.setStyle(TableStyle([
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
            ]))

            desc_lines = job.get("description", "").split("\n")
            desc_paragraphs = []
            for line in desc_lines:
                line = line.strip()
                if line.startswith("-") or line.startswith("•"):
                    desc_paragraphs.append(
                        Paragraph(f"• {line.lstrip('-•').strip()}", st["body"])
                    )
                elif line:
                    desc_paragraphs.append(Paragraph(line, st["body"]))

            block = [
                header_table,
                Paragraph(job.get("company", ""), st["company"]),
            ] + desc_paragraphs + [Spacer(1, 5)]
            story.append(KeepTogether(block))

    # ── Education ────────────────────────────────────────────────────────────
    education = resume_data.get("education", [])
    if education:
        story.append(Paragraph("Education", st["section_header"]))
        story.append(section_divider(palette))
        for edu in education:
            degree_field = f"{edu.get('degree', '')} in {edu.get('field', '')}"
            date_str = f"{edu.get('start_date', '')} – {edu.get('end_date', '')}"

            header_table = Table(
                [[
                    Paragraph(degree_field, st["job_title"]),
                    Paragraph(date_str, st["date"]),
                ]],
                colWidths=["70%", "30%"],
            )
            header_table.setStyle(TableStyle([
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
            ]))

            gpa_text = f"  •  GPA: {edu['gpa']}" if edu.get("gpa") else ""
            block = [
                header_table,
                Paragraph(edu.get("institution", "") + gpa_text, st["company"]),
                Spacer(1, 5),
            ]
            story.append(KeepTogether(block))

    # ── Skills ───────────────────────────────────────────────────────────────
    skills = resume_data.get("skills", [])
    if skills:
        story.append(Paragraph("Skills", st["section_header"]))
        story.append(section_divider(palette))

        # Arrange skills in 3 columns
        chunk_size = max(1, (len(skills) + 2) // 3)
        cols = [skills[i:i + chunk_size] for i in range(0, len(skills), chunk_size)]
        while len(cols) < 3:
            cols.append([])

        max_rows = max(len(c) for c in cols)
        table_data = []
        for row_i in range(max_rows):
            row = []
            for col in cols:
                val = f"• {col[row_i]}" if row_i < len(col) else ""
                row.append(Paragraph(val, st["skill"]))
            table_data.append(row)

        skill_table = Table(table_data, colWidths=["33%", "33%", "34%"])
        skill_table.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 1),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
        ]))
        story.append(skill_table)
        story.append(Spacer(1, 6))

    # ── Projects ─────────────────────────────────────────────────────────────
    projects = resume_data.get("projects", [])
    if projects:
        story.append(Paragraph("Projects", st["section_header"]))
        story.append(section_divider(palette))
        for proj in projects:
            name_url = proj.get("name", "")
            if proj.get("url"):
                name_url = f'{proj["name"]}  —  {proj["url"]}'

            block = [
                Paragraph(name_url, st["job_title"]),
                Paragraph(
                    f'<i>Technologies: {proj.get("technologies", "")}</i>',
                    st["company"],
                ),
                Paragraph(proj.get("description", ""), st["body"]),
                Spacer(1, 5),
            ]
            story.append(KeepTogether(block))

    # ── Certifications ───────────────────────────────────────────────────────
    certifications = resume_data.get("certifications", [])
    if certifications:
        story.append(Paragraph("Certifications", st["section_header"]))
        story.append(section_divider(palette))
        for cert in certifications:
            header_table = Table(
                [[
                    Paragraph(cert.get("name", ""), st["job_title"]),
                    Paragraph(cert.get("date", ""), st["date"]),
                ]],
                colWidths=["70%", "30%"],
            )
            header_table.setStyle(TableStyle([
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
            ]))
            block = [
                header_table,
                Paragraph(cert.get("issuer", ""), st["company"]),
                Spacer(1, 5),
            ]
            story.append(KeepTogether(block))

    doc.build(story)
    return buffer.getvalue()
