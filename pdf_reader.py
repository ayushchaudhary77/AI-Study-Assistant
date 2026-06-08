from pypdf import PdfReader

def extract_text(pdf_file):
    reader = PdfReader(pdf_file)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text
def extract_text(pdf_file):
    reader = PdfReader(pdf_file)

    text = ""

    for i, page in enumerate(reader.pages):
        page_text = page.extract_text()

        print(f"Page {i+1}: {page_text}")

        if page_text:
            text += page_text

    return text