
from pathlib import Path
import fitz

# 1. Find the main project folder
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# 2. Define the PDF location
pdf_file = (
    PROJECT_ROOT
    / "data"
    / "sample_documents"
    / "sample_clinical_report.pdf"
)

# 3. Define where extracted text will be saved
output_folder = PROJECT_ROOT / "data" / "processed"
output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "extracted_clinical_text.txt"

# 4. Open the PDF
document = fitz.open(pdf_file)

extracted_text = ""

# 5. Extract text from every page
for page_number, page in enumerate(document, start=1):

    page_text = page.get_text()

    extracted_text += f"\n--- PAGE {page_number} ---\n"
    extracted_text += page_text

# 6. Close the PDF
document.close()

# 7. Save extracted text
with open(output_file, "w", encoding="utf-8") as file:
    file.write(extracted_text)

# 8. Display the results
print("PDF text extraction completed!")
print(f"Pages processed: {page_number}")
print(f"Output saved to: {output_file}")

print("\nExtracted Text:\n")
print(extracted_text)
