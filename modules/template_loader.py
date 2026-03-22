from docx import Document
import pdfplumber

def load_docx_template(file):
    doc = Document(file)
    text = ""
    
    for para in doc.paragraphs:
        if para.text.strip():
            text += para.text.strip() + "\n"
    
    return text

def load_pdf_template(file):
    text = ""
    
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            content = page.extract_text()
            if content:
                text += content + "\n"
    
    return text

def manual_template(headings):
    template = ""
    for heading in headings:
        if heading.strip():
            template += f"## {heading.strip()}\n(content)\n\n"  # ✅ adds ## so LLM treats them as sections
    return template
    