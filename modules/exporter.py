from docx import Document
from docx.shared import Pt
from io import BytesIO
import re

def export_to_docx(text):

    doc = Document()

    for line in text.split("\n"):

        clean_line = line.strip()

        if not clean_line:
            continue

        # ✅ H1 Heading
        if clean_line.startswith("# "):
            heading = clean_line[2:].strip()
            h=doc.add_heading(heading, level=1)
            for run in h.runs:
                run.font.size = Pt(28)  # ✅ make title bigger

        # ✅ H2 Heading
        elif clean_line.startswith("## "):
            heading = clean_line[3:].strip()
            h = doc.add_heading(heading, level=2)
            for run in h.runs:
                run.font.size = Pt(18)  # ✅ make title bigger

        # ✅ H3 Heading
        elif clean_line.startswith("### "):
            heading = clean_line[4:].strip()
            h = doc.add_heading(heading, level=3)
            for run in h.runs:
                run.font.size = Pt(14)  # ✅ make title bigger

        # ✅ Handle **bold text** used as headings - more flexible matching
        elif clean_line.startswith("**") and clean_line.endswith("**"):
            heading = clean_line.strip("*").strip()
            h = doc.add_heading(heading, level=2)
            for run in h.runs:
                run.font.size = Pt(18)  # ✅ make title bigger

        else:
            # ✅ Clean any inline **bold** markers from paragraph text
            clean_line = re.sub(r'\*\*(.*?)\*\*', r'\1', clean_line)
            p = doc.add_paragraph(clean_line)
            p.paragraph_format.space_after = Pt(6)

    buffer = BytesIO()
    doc.save(buffer)
    buffer.seek(0)

    return buffer