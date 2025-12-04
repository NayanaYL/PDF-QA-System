# Quick Start Guide

## Prerequisites

- Python 3.8 or higher installed on your system
- pip (Python package installer)

## Step-by-Step Instructions

### Step 1: Open Terminal/Command Prompt

- **Windows**: Press `Win + R`, type `cmd` or `powershell`, and press Enter
- **Mac/Linux**: Open Terminal

### Step 2: Navigate to Project Directory

```bash
cd C:\Users\Navya\Desktop\document_reader
```

(Or navigate to wherever you saved the project)

### Step 3: Create Virtual Environment (Recommended)

This keeps your project dependencies isolated:

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

You should see `(venv)` at the beginning of your command prompt when activated.

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- streamlit (web framework)
- PyPDF2 (PDF processing)
- python-docx (Word document processing)
- sentence-transformers (AI embeddings)
- And other required packages

**Note**: This may take a few minutes, especially when installing sentence-transformers.

### Step 5: Run the Application

```bash
streamlit run app.py
```

### Step 6: Use the Application

1. The app will automatically open in your web browser (usually at `http://localhost:8501`)
2. If it doesn't open automatically, look for a URL in the terminal output and open it manually
3. Upload a PDF or DOCX file using the sidebar
4. Click "Extract Text & Load Document"
5. Ask questions about your document!

## Troubleshooting

### Issue: "python is not recognized"
- Make sure Python is installed and added to PATH
- Try using `python3` instead of `python`
- On Windows, you might need to use `py` instead

### Issue: "pip is not recognized"
- Install pip or use `python -m pip` instead
- Example: `python -m pip install -r requirements.txt`

### Issue: Port 8501 is already in use
- Streamlit will automatically try the next available port (8502, 8503, etc.)
- Or stop the other application using that port

### Issue: Model download fails
- Check your internet connection
- The model (~90MB) downloads on first use
- It's cached locally after first download

### Issue: Import errors after installation
- Make sure you activated the virtual environment
- Try reinstalling: `pip install --upgrade -r requirements.txt`

## Stopping the Application

- Press `Ctrl + C` in the terminal where Streamlit is running
- Or close the terminal window

## Next Steps

- Try uploading different types of documents
- Experiment with various questions
- Check the main README.md for more details about the project

