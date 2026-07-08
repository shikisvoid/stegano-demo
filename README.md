# PDF Embed Text Tool

A small tool to upload a PDF and embed specified text as invisible, extractable content.

## Setup

1. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   python3 -m pip install -r requirements.txt
   ```

## CLI usage

Embed text in a PDF file:
```bash
python pdf_hide_tool.py input.pdf -t "secret" -t "confidential" -o output.pdf
```

## Web usage

Run the Flask app:
```bash
python3 web_app.py
```
Open `http://127.0.0.1:5000` in your browser.

Enter the phrases to embed separated by semicolons and download the updated PDF.
