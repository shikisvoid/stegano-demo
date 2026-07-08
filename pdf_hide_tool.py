import argparse
import os

import fitz


def embed_text_in_pdf(input_path, output_path, phrases):
    with fitz.open(input_path) as doc:
        _embed_phrases(doc, phrases)
        doc.save(output_path)


def embed_text_from_bytes(pdf_bytes, phrases):
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    _embed_phrases(doc, phrases)
    return doc.write()


def _embed_phrases(doc, phrases):
    clean_phrases = [phrase.strip() for phrase in phrases if phrase and phrase.strip()]
    if not clean_phrases:
        return

    hidden_payload = "\n".join(clean_phrases)

    for page in doc:
        # Render mode 3 writes text without painting it, so the text remains
        # embedded/extractable while staying visually invisible.
        page.insert_text(
            fitz.Point(36, 36),
            hidden_payload,
            fontsize=12,
            fontname="helv",
            render_mode=3,
        )


def make_output_path(input_path):
    base, ext = os.path.splitext(input_path)
    return f"{base}.embedded{ext}"


def parse_args():
    parser = argparse.ArgumentParser(description="Embed invisible text into a PDF.")
    parser.add_argument("input_pdf", help="Path to the input PDF file.")
    parser.add_argument("--text", "-t", required=True, action="append",
                        help="Text phrase to embed. Use multiple -t flags for multiple phrases.")
    parser.add_argument("--output", "-o", help="Output PDF path. Defaults to input_pdf.embedded.pdf")
    return parser.parse_args()


def main():
    args = parse_args()
    output_path = args.output or make_output_path(args.input_pdf)
    embed_text_in_pdf(args.input_pdf, output_path, args.text)
    print(f"Saved embedded text PDF to: {output_path}")


if __name__ == "__main__":
    main()
