import io
from flask import Flask, flash, redirect, render_template, request, send_file, url_for

from pdf_hide_tool import embed_text_from_bytes

app = Flask(__name__)
app.secret_key = "pdf-hide-secret"


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        pdf_file = request.files.get("pdf_file")
        hidden_text = request.form.get("hidden_text", "").strip()
        if not pdf_file or not hidden_text:
            flash("Please upload a PDF and enter text to embed.")
            return redirect(url_for("index"))

        phrases = [phrase.strip() for phrase in hidden_text.split(";") if phrase.strip()]
        if not phrases:
            flash("Enter at least one phrase separated by semicolons.")
            return redirect(url_for("index"))

        pdf_bytes = pdf_file.read()
        output_bytes = embed_text_from_bytes(pdf_bytes, phrases)
        output_name = f"{pdf_file.filename.rsplit('.', 1)[0]}_embedded.pdf"

        return send_file(
            io.BytesIO(output_bytes),
            mimetype="application/pdf",
            as_attachment=True,
            download_name=output_name,
        )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True, port=5000)
