
from pathlib import Path
import fitz

# Find the main project folder
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Define input and output paths
input_file = PROJECT_ROOT / "data" / "sample_documents" / "sample_clinical_report.txt"
output_file = PROJECT_ROOT / "data" / "sample_documents" / "sample_clinical_report.pdf"

# Read the clinical report
with open(input_file, "r", encoding="utf-8") as file:
    report_text = file.read()

# Create a new PDF
document = fitz.open()
page = document.new_page()

# Add text to the PDF
page.insert_textbox(
    fitz.Rect(50, 50, 550, 780),
    report_text,
    fontsize=11,
    fontname="helv",
    lineheight=1.5
)

# Save the PDF
document.save(output_file)
document.close()

print("Sample clinical PDF created successfully!")
print(f"Saved at: {output_file}")
