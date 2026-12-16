import pdfplumber

def extract_resume_text(pdf_path):

    with pdfplumber.open(pdf_path) as pdf:

        text = ""

        for page in pdf.pages:
            text += page.extract_text() or ""

    return text