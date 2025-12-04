# Document Question & Answering System

A Python application that extracts text from PDF and DOC/DOCX files and answers questions based on the document content using semantic search and embeddings.

## Features

- 📄 **Multi-format Support**: Handles PDF and DOC/DOCX files
- 🔍 **Intelligent Q&A**: Uses sentence transformers and semantic similarity to find relevant answers
- 💬 **Interactive Interface**: User-friendly Streamlit web interface
- 📊 **Context Highlighting**: Shows relevant document sections for each answer
- 🚀 **Easy to Use**: Simple upload and question interface

## Installation

1. **Clone or download this repository**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

   Note: The first time you run the application, it will download the sentence transformer model (~90MB), which may take a few minutes.

## Usage

1. **Start the application**:
   ```bash
   streamlit run app.py
   ```

2. **Upload a document**:
   - Use the sidebar to upload a PDF or DOC/DOCX file
   - Click "Extract Text & Load Document" to process it

3. **Ask questions**:
   - Enter your question in the text area
   - Click "Ask Question" to get an answer
   - View relevant document sections in the expandable section

## How It Works

1. **Text Extraction**: 
   - PDF files are processed using PyPDF2
   - DOC/DOCX files are processed using python-docx

2. **Document Processing**:
   - The extracted text is split into overlapping chunks
   - Each chunk is converted to an embedding vector using sentence transformers

3. **Question Answering**:
   - Your question is converted to an embedding
   - The system finds the most similar document chunks using cosine similarity
   - Relevant chunks are combined to generate an answer

## Project Structure

```
document_reader/
├── app.py                 # Main Streamlit application
├── text_extractor.py      # PDF and DOC text extraction utilities
├── qa_system.py          # Question-answering system with embeddings
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Dependencies

- **streamlit**: Web interface framework
- **PyPDF2**: PDF text extraction
- **python-docx**: DOC/DOCX text extraction
- **sentence-transformers**: Text embeddings for semantic search
- **faiss-cpu**: Efficient similarity search (optional, for future enhancements)
- **numpy**: Numerical operations
- **pandas**: Data manipulation

## Limitations

- The current answer generation is extraction-based. For more sophisticated answers, consider integrating with an LLM API (OpenAI, Anthropic, etc.)
- Very large documents may take longer to process
- Complex PDF layouts might not extract perfectly
- DOC files (not DOCX) require additional libraries for full support

## Future Enhancements

- Integration with LLM APIs for better answer generation
- Support for more file formats (TXT, RTF, etc.)
- Batch question processing
- Export answers to file
- Multi-document support
- Chat history

## Troubleshooting

**Issue**: Model download fails
- **Solution**: Check your internet connection. The model is downloaded on first run.

**Issue**: PDF extraction returns empty text
- **Solution**: Some PDFs are image-based. Consider using OCR (Tesseract) for such files.

**Issue**: DOCX extraction fails
- **Solution**: Ensure the file is not corrupted and is a valid DOCX format.

## License

This project is open source and available for personal and commercial use.

