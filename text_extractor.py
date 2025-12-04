"""
Text extraction utilities for PDF and DOC/DOCX files.
"""
import PyPDF2
from docx import Document
from typing import Optional
import io


def extract_text_from_pdf(file) -> str:
    """
    Extract text content from a PDF file.
    
    Args:
        file: File object (from Streamlit file uploader)
        
    Returns:
        str: Extracted text content
    """
    try:
        pdf_reader = PyPDF2.PdfReader(file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text.strip()
    except Exception as e:
        raise Exception(f"Error extracting text from PDF: {str(e)}")


def extract_text_from_docx(file) -> str:
    """
    Extract text content from a DOCX file.
    
    Args:
        file: File object (from Streamlit file uploader)
        
    Returns:
        str: Extracted text content
    """
    try:
        doc = Document(io.BytesIO(file.read()))
        text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
        return text.strip()
    except Exception as e:
        error_msg = str(e)
        if "application/msword" in error_msg or "Invalid file format" in error_msg:
            raise Exception(
                "DOC files (older format) are not directly supported. "
                "Please convert to DOCX format or use a PDF. "
                f"Error details: {error_msg}"
            )
        raise Exception(f"Error extracting text from DOCX: {error_msg}")


def extract_text(file, file_type: str) -> str:
    """
    Extract text from a file based on its type.
    
    Args:
        file: File object (from Streamlit file uploader)
        file_type: MIME type of file
        
    Returns:
        str: Extracted text content
        
    Note:
        DOC files (application/msword) are not fully supported.
        Please convert to DOCX format for best results.
    """
    if file_type == "application/pdf":
        return extract_text_from_pdf(file)
    elif file_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        # DOCX format (modern Word format)
        file.seek(0)
        return extract_text_from_docx(file)
    elif file_type == "application/msword":
        # DOC format (older Word format) - attempt extraction but may fail
        file.seek(0)
        try:
            return extract_text_from_docx(file)
        except Exception as e:
            raise Exception(
                "DOC files (older format) require conversion to DOCX. "
                "Please save your document as DOCX format and try again. "
                f"Original error: {str(e)}"
            )
    else:
        raise ValueError(
            f"Unsupported file type: {file_type}. "
            "Supported formats: PDF, DOCX"
        )

