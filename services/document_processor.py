import io
import pypdf
import docx


def extract_text(file) -> str:
    """
    Extract text from uploaded files (PDF, DOCX, or TXT).
    
    Args:
        file: Streamlit UploadedFile object
        
    Returns:
        Extracted text content as string
    """
    if not file:
        return ""
    
    name = file.name.lower()
    
    if name.endswith(".txt"):
        return file.read().decode("utf-8", errors="ignore")
    
    if name.endswith(".pdf"):
        pdf = pypdf.PdfReader(io.BytesIO(file.read()))
        return "\n".join((p.extract_text() or "") for p in pdf.pages)
    
    if name.endswith(".docx"):
        d = docx.Document(io.BytesIO(file.read()))
        return "\n".join(p.text for p in d.paragraphs)
    
    return ""
