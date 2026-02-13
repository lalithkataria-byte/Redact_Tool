# Offline Deployment Guide for PrivacyRedact

This guide provides steps to deploy the Redact Tool on a machine without internet access.

## Phase 1: Preparation (Machine with Internet)

You will need an internet-enabled machine to download the required dependencies and models.

### 1. Clone the Repository
Ensure you have the latest code:
```bash
git clone <your-repository-url>
cd Redact-Tool
```

### 2. Download Python Wheels and AI Models
We have provided a script `scripts/bundle_dependencies.py` to automate this.

Run the following command:
```bash
python scripts/bundle_dependencies.py
```

This will create a folder named `offline_bundle` containing:
- `wheels/`: All required Python libraries.
- `models/`: Pre-downloaded spaCy models.
- `installers/`: (Optional) Links to download Tesseract and Python.

### 3. Download Tesseract OCR
Download the Tesseract installer for Windows from:
- [Tesseract Windows Installer](https://github.com/UB-Mannheim/tesseract/wiki) (e.g., `tesseract-ocr-w64-setup-v5.x.x.exe`)
Move this installer into the `offline_bundle/installers/` directory.

### 4. Copy to Offline Machine
Copy the entire `offline_bundle` folder to your target offline machine via a USB drive or local network.

---

## Phase 2: Installation (Offline Machine)

### 1. Install Python
If Python is not installed, run the Python installer from `offline_bundle/installers/`. Ensure "Add Python to PATH" is checked.

### 2. Install Tesseract OCR
Run the Tesseract installer.
> [!IMPORTANT]
> Note the installation path (usually `C:\Program Files\Tesseract-OCR`).
> After installation, ensure `tesseract.exe` is in your System PATH.

### 3. Install Python Dependencies
Open a terminal in the repository folder on the offline machine and run:
```bash
pip install --no-index --find-links=offline_bundle/wheels -r requirements.txt
```

### 4. Install the AI Model
Run:
```bash
pip install offline_bundle/models/en_core_web_sm-3.7.1-py3-none-any.whl
```
*(Filename may vary slightly based on the version downloaded by the script).*

---

## Phase 3: Run the Tool

You can now start the tool as usual:

### GUI Mode
```bash
python main.py
```

### CLI Mode
```bash
python cli.py "C:/Input/Path" -o "C:/Output/Path"
```
