import zipfile
import os
from pypdf import PdfReader, PdfWriter

zip_path = "first_100_job_pdfs.zip"
extract_dir = "job_pdfs"
output_pdf = "merged_100_job_descriptions.pdf"

os.makedirs(extract_dir, exist_ok=True)

# Extract PDFs
with zipfile.ZipFile(zip_path, "r") as z:
    z.extractall(extract_dir)

writer = PdfWriter()

for pdf in sorted(os.listdir(extract_dir)):
    if pdf.endswith(".pdf"):
        reader = PdfReader(os.path.join(extract_dir, pdf))
        for page in reader.pages:
            writer.add_page(page)

with open(output_pdf, "wb") as f:
    writer.write(f)

print("✅ Merged PDF created:", output_pdf)
