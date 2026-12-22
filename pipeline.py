
import os
import csv
import io
from Bio import SeqIO

# =================================
# 1. PARAMETERS
# =================================

INPUT_FILE = "input/sequences.fasta"
INTERMEDIATE_FILE = "intermediate/parsed_sequences.csv"
OUTPUT_FILE = "output/sequence_analysis.csv"
REPORT_FILE = "output/final_report.txt"

# =================================
# 2. CREATE DIRECTORIES
# =================================

os.makedirs("input", exist_ok=True)
os.makedirs("intermediate", exist_ok=True)
os.makedirs("output", exist_ok=True)

# =================================
# 3. PARSE FASTA FILE
# =================================

parsed_data = []

# Read and clean leading/trailing whitespace from the FASTA file
with open(INPUT_FILE, "r") as file:
    cleaned_content = file.read().strip()

# Parse using StringIO to handle the cleaned content
for record in SeqIO.parse(io.StringIO(cleaned_content), "fasta"):
    sequence = str(record.seq).upper()
    parsed_data.append({
        "Sequence_ID": record.id,
        "Sequence": sequence,
        "Length": len(sequence)
    })

print("FASTA parsing completed!")

# =================================
# 4. SAVE INTERMEDIATE FILE
# =================================

with open(INTERMEDIATE_FILE, "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["Sequence_ID", "Sequence", "Length"]
    )
    writer.writeheader()
    writer.writerows(parsed_data)

print("Intermediate file saved!")

# =================================
# 5. DNA SEQUENCE ANALYSIS
# =================================

analysis_data = []

for item in parsed_data:
    sequence = item["Sequence"]
    A = sequence.count("A")
    T = sequence.count("T")
    G = sequence.count("G")
    C = sequence.count("C")
    total = len(sequence)

    gc_content = ((G + C) / total) * 100 if total > 0 else 0

    analysis_data.append({
        "Sequence_ID": item["Sequence_ID"],
        "Length": total,
        "A": A,
        "T": T,
        "G": G,
        "C": C,
        "GC_Content": round(gc_content, 2)
    })

print("DNA analysis completed!")

# =================================
# 6. SAVE FINAL CSV
# =================================

with open(OUTPUT_FILE, "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "Sequence_ID", "Length",
            "A", "T", "G", "C", "GC_Content"
        ]
    )
    writer.writeheader()
    writer.writerows(analysis_data)

print("Analysis CSV saved!")

# =================================
# 7. GENERATE REPORT
# =================================

report = "DNA SEQUENCE ANALYSIS REPORT\n"
report += "=" * 40 + "\n\n"

for result in analysis_data:
    report += f"Sequence ID: {result['Sequence_ID']}\n"
    report += f"Length: {result['Length']}\n"
    report += f"A: {result['A']}\n"
    report += f"T: {result['T']}\n"
    report += f"G: {result['G']}\n"
    report += f"C: {result['C']}\n"
    report += f"GC Content: {result['GC_Content']}%\n"
    report += "-" * 40 + "\n"

with open(REPORT_FILE, "w") as file:
    file.write(report)

print("Final report generated!")
print("\nPIPELINE EXECUTION COMPLETED SUCCESSFULLY!")
