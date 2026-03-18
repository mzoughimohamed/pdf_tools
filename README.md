📄 PDF Processing Scripts (PyMuPDF)

Lightweight CLI tools to:

📸 Convert PDF pages → high-resolution images

✂️ Split PDFs into smaller parts

🎯 Select specific pages or ranges

Built with PyMuPDF (fitz) → fast, no Poppler dependency, production-friendly.

📁 Project Structure
pdf-tools/
│
├── pdf2images.py     # Convert PDF pages to images
├── pdfsplitter.py    # Split PDF into smaller PDFs
├── requirements.txt
└── README.md
⚙️ Installation
pip install pymupdf

That’s it. No external system dependencies needed.

📸 pdf2images.py — Convert PDF to Images
Basic Usage
python pdf2images.py input.pdf
Output Directory
python pdf2images.py input.pdf -o images/
High Resolution (DPI Control via Zoom)
python pdf2images.py input.pdf -z 4

Default: 4.0 → ~288 DPI

Formula: DPI = 72 × zoom

Extract Specific Pages
# Single page
python pdf2images.py input.pdf -p 3

# Range
python pdf2images.py input.pdf -p 1-5

# All pages (default)
python pdf2images.py input.pdf -p all
Output Example
images/
├── document_page_1.png
├── document_page_2.png
└── ...
✂️ pdfsplitter.py — Split PDF
Split by Number of Pages
python pdfsplitter.py input.pdf -n 5

➡️ Splits into chunks of 5 pages each

Custom Output Directory
python pdfsplitter.py input.pdf -n 5 -o splits/
Split Specific Pages Only
# Single page
python pdfsplitter.py input.pdf -n 2 -p 3

# Range
python pdfsplitter.py input.pdf -n 2 -p 1-6
Output Example
splits/
├── document_part_01.pdf
├── document_part_02.pdf
└── ...
🧠 Key Features

⚡ Fast rendering (PyMuPDF backend)

🎯 Page-level control (-p)

🔍 High-quality image extraction (-z)

📦 Clean CLI interface

🚫 No Poppler required (unlike pdf2image)

📌 CLI Arguments Summary
pdf2images.py
Argument	Description
input	Input PDF file
-o, --output	Output directory
-z, --zoom	Resolution scale (default: 4.0)
-p, --pages	Pages (all, 3, 1-5)
pdfsplitter.py
Argument	Description
input	Input PDF file
-o, --output	Output directory
-n, --pages-per-part	Pages per split (required)
-p, --pages	Pages (all, 3, 1-5)
🧪 Example Workflow (OCR Pipeline)
# Step 1: Split large PDF
python pdfsplitter.py big.pdf -n 10 -o chunks/

# Step 2: Convert each chunk to images
python pdf2images.py chunks/chunk_1.pdf -o images/

# Step 3: Run OCR
python ocr.py images/
⚠️ Notes

High zoom = better OCR accuracy but more memory usage

Splitting first is recommended for large PDFs

Page ranges are 1-based (human-friendly)

🛠️ Future Improvements

Batch processing (folder input)

Parallel processing

Direct OCR integration (Tesseract / LLM Vision)

Async pipeline (Celery for scaling)