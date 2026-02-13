# PrivacyRedact - Offline Redaction Tool

A privacy-first, 100% offline document redaction tool designed for secure handling of sensitive client data in professional environments (e.g., Chartered Accountant offices).

## Features
- **Offline Processing**: No data ever leaves your machine.
- **Multiformat Support**: Redacts PDF, DOCX, XLSX, and Images (PNG/JPG).
- **Hybrid Detection**: 
  - **Regex**: Structured IDs (PAN, Aadhaar, GSTIN, TAN, Mobile, Email).
  - **Local AI (NER)**: Unstructured data like Names and Addresses (via spaCy).
- **True Redaction**: Removes content permanently from files, making it irrecoverable.
- **Batch Processing**: Process entire folders at once.
- **Desktop UI**: Clean, easy-to-use interface with drag-and-drop.

## Setup Instructions

### 1. Prerequisites
- **Python 3.10+**
- **Tesseract OCR**: 
  - [Download for Windows](https://github.com/UB-Mannheim/tesseract/wiki)
  - Ensure `tesseract.exe` is in your PATH or update the path in `engine/ocr.py`.

### 2. Installation
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Download the NLP model:
   ```bash
   python -m spacy download en_core_web_sm
   ```

## Usage

### GUI Mode
Run the tool with a desktop interface:
```bash
python main.py
```

### CLI Mode (Batch Automation)
Redact all files in a folder:
```bash
python cli.py "C:/Path/To/Your/Documents" -o "C:/Path/To/Output"
```

## Supported PII
- **PAN**: Permanent Account Number
- **GSTIN**: GST Identification Number
- **Aadhaar**: UIDAI Aadhaar Number
- **TAN**: Tax Deduction Account Number
- **Mobile & Email**
- **Person Names & Addresses** (via Local AI)
