# ai_utils/file_tools.py
import os
import PyPDF2

def summarize_pdf(filename: str) -> str:
    """
    Extract and summarize text from a PDF file.
    
    Args:
        filename: Path to the PDF file
        
    Returns:
        Summary or error message
    """
    try:
        # Check if file exists
        if not os.path.exists(filename):
            return f"Error: File '{filename}' not found."
        
        # Check if it's a PDF
        if not filename.lower().endswith('.pdf'):
            return "Error: File must be a PDF."
        
        # Read PDF
        with open(filename, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            num_pages = len(pdf_reader.pages)
            
            # Extract text from all pages
            text = ""
            for page_num in range(num_pages):
                page = pdf_reader.pages[page_num]
                text += page.extract_text() + "\n"
            
            # Basic summarization (first 500 characters)
            if not text.strip():
                return "Error: Could not extract text from PDF. The PDF might be image-based or encrypted."
            
            # Create a simple summary
            text = text.strip()
            summary = f"PDF Summary ({num_pages} pages):\n\n"
            
            # Take first 500 characters as preview
            if len(text) > 500:
                summary += text[:500] + "..."
            else:
                summary += text
            
            return summary
            
    except Exception as e:
        return f"Error processing PDF: {str(e)}"


def read_text_file(filename: str) -> str:
    """
    Read content from a text file.
    
    Args:
        filename: Path to the text file
        
    Returns:
        File content or error message
    """
    try:
        if not os.path.exists(filename):
            return f"Error: File '{filename}' not found."
        
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
        
        return content if content.strip() else "File is empty."
        
    except Exception as e:
        return f"Error reading file: {str(e)}"