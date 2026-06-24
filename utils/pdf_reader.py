import fitz  # PyMuPDF

def extract_text_from_pdf(pdf_path):
    """
    Extracts plain text from a given PDF file using PyMuPDF.
    Returns a string containing all the text.
    """
    text = ""
    try:
        # Open the PDF file
        doc = fitz.open(pdf_path)
        
        # Iterate through every page and extract text
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            text += page.get_text()
            
        doc.close()
    except Exception as e:
        print(f"Error reading PDF {pdf_path}: {e}")
        return None
        
    return text.strip()