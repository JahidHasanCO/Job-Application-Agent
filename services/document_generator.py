import io
import docx


def md_to_docx(md_text: str) -> bytes:
    """
    Convert markdown text to DOCX format.
    
    Converts basic markdown formatting to Word document styles:
    - Headers: # becomes Heading 1, ## becomes Heading 2, etc.
    - Lists: - or * becomes bullet points
    
    Args:
        md_text: Markdown formatted text
        
    Returns:
        DOCX file content as bytes
    """
    doc = docx.Document()
    
    for raw in md_text.splitlines():
        line = raw.rstrip()
        
        if not line:
            doc.add_paragraph("")
            continue
        
        if line.startswith("#"):
            level = min(len(line) - len(line.lstrip("#")), 3)
            doc.add_heading(line.lstrip("#").strip(), level=level)
        elif line.startswith(("- ", "* ")):
            doc.add_paragraph(line[2:].strip(), style="List Bullet")
        else:
            doc.add_paragraph(line)
    
    bio = io.BytesIO()
    doc.save(bio)
    bio.seek(0)
    return bio.read()
