from PyPDF2 import PdfReader
from docx import Document

def load_documents(uploaded_files):
    texts = []
    for file in uploaded_files:
        if file.name.endswith('.pdf'):
            reader = PdfReader(file)
            text = ''.join(page.extract_text() for page in reader.pages)
        elif file.name.endswith('.docx'):
            doc = Document(file)
            text = '\n'.join(p.text for p in doc.paragraphs)
        else:
            text = file.read().decode('utf-8')
        texts.append(text)
    return texts
