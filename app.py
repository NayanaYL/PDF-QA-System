"""
Main Streamlit application for document Q&A system.
"""
import streamlit as st
from text_extractor import extract_text
from qa_system import QASystem
import os


# Page configuration
st.set_page_config(
    page_title="Document Q&A System",
    page_icon="📄",
    layout="wide"
)

# Initialize session state
if 'qa_system' not in st.session_state:
    st.session_state.qa_system = QASystem()
    st.session_state.document_loaded = False
    st.session_state.extracted_text = ""
    st.session_state.file_name = ""

# Title and description
st.title("📄 Document Question & Answering System")
st.markdown("""
Upload a PDF or DOC/DOCX file, and ask questions about its content!
""")

# Sidebar for file upload
with st.sidebar:
    st.header("📤 Upload Document")
    uploaded_file = st.file_uploader(
        "Choose a file",
        type=['pdf', 'docx', 'doc'],
        help="Supported formats: PDF, DOCX, DOC"
    )
    
    if uploaded_file is not None:
        # Display file info
        st.success(f"File uploaded: {uploaded_file.name}")
        st.info(f"File size: {uploaded_file.size / 1024:.2f} KB")
        st.info(f"File type: {uploaded_file.type}")
        
        # Extract text button
        if st.button("Extract Text & Load Document", type="primary"):
            with st.spinner("Extracting text from document..."):
                try:
                    # Reset file pointer
                    uploaded_file.seek(0)
                    
                    # Extract text
                    extracted_text = extract_text(uploaded_file, uploaded_file.type)
                    
                    if extracted_text:
                        st.session_state.extracted_text = extracted_text
                        st.session_state.file_name = uploaded_file.name
                        
                        # Load document into QA system
                        with st.spinner("Processing document for Q&A..."):
                            st.session_state.qa_system.load_document(extracted_text)
                            st.session_state.document_loaded = True
                        
                        st.success("✅ Document loaded successfully!")
                        st.info(f"Extracted {len(extracted_text)} characters")
                    else:
                        st.error("No text could be extracted from the document.")
                        st.session_state.document_loaded = False
                        
                except Exception as e:
                    st.error(f"Error processing file: {str(e)}")
                    st.session_state.document_loaded = False
    
    # Display document status
    st.divider()
    if st.session_state.document_loaded:
        st.success("✅ Document Ready")
        st.caption(f"File: {st.session_state.file_name}")
    else:
        st.warning("⚠️ No document loaded")

# Main content area
if st.session_state.document_loaded:
    # Question input
    st.header("💬 Ask a Question")
    
    # Text area for question
    question = st.text_area(
        "Enter your question about the document:",
        height=100,
        placeholder="e.g., What is the main topic of this document? Who is the author? What are the key findings?"
    )
    
    col1, col2 = st.columns([1, 5])
    with col1:
        ask_button = st.button("Ask Question", type="primary")
    
    # Process question
    if ask_button and question:
        with st.spinner("Finding answer..."):
            answer, relevant_chunks = st.session_state.qa_system.answer_question(question)
            
            # Display answer
            st.header("📝 Answer")
            st.info(answer)
            
            # Display relevant chunks
            with st.expander("🔍 View Relevant Document Sections", expanded=False):
                for i, chunk in enumerate(relevant_chunks, 1):
                    st.markdown(f"**Section {i}:**")
                    st.text(chunk)
                    st.divider()
    
    # Display document preview
    with st.expander("📖 View Extracted Text", expanded=False):
        st.text_area(
            "Document Content",
            st.session_state.extracted_text,
            height=400,
            disabled=True
        )
        
else:
    # Welcome message
    st.info("👈 Please upload a document from the sidebar to get started.")
    
    # Instructions
    st.markdown("""
    ### How to use:
    1. **Upload a document** using the sidebar (PDF or DOC/DOCX format)
    2. Click **"Extract Text & Load Document"** to process the file
    3. Once loaded, ask questions about the document content
    4. The system will find relevant sections and provide answers
    
    ### Supported file formats:
    - PDF (`.pdf`)
    - Microsoft Word (`.docx`, `.doc`)
    
    ### Features:
    - ✅ Automatic text extraction from PDF and DOC files
    - ✅ Intelligent question-answering using semantic search
    - ✅ Relevant context highlighting
    - ✅ Full document preview
    """)

