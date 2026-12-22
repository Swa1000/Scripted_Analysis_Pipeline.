# Scripted_Analysis_Pipeline.
An automated DNA sequence analysis pipeline using Python and Biopython for FASTA parsing, nucleotide composition, GC content calculation, and report generation.
# Scripted DNA Sequence Analysis Pipeline

## Project Overview
This project implements an automated DNA sequence analysis pipeline using Python and Biopython.

It reads DNA sequences from a FASTA file, performs sequence analysis, calculates nucleotide composition and GC content, and generates CSV files and a text report.

## Objectives
- Parse DNA sequences from FASTA files.
- Calculate sequence length.
- Count A, T, G and C nucleotides.
- Calculate GC content.
- Save intermediate and final results.
- Automate the complete analysis using a single Python script.

## Technologies Used
- Python
- Biopython
- CSV module
- OS module
- Argparse module
- Google Colab

## Project Structure
```text
Scripted_Analysis_Pipeline/
├── input/
│   └── sequences.fasta
├── intermediate/
│   └── parsed_sequences.csv
├── output/
│   ├── sequence_analysis.csv
│   └── final_report.txt
├── pipeline.py
├── requirements.txt
└── README.md
```

## Installation
Install the required dependency:

```bash
pip install -r requirements.txt
```

## How to Run

Run the complete pipeline:

```bash
python pipeline.py
```

To provide a different FASTA input file:

```bash
python pipeline.py --input input/sequences.fasta
```

## Output Files
1. `parsed_sequences.csv` – Intermediate parsed sequence information.
2. `sequence_analysis.csv` – Nucleotide composition, sequence length and GC content.
3. `final_report.txt` – Automatically generated analysis report.

## Conclusion
This project demonstrates the automation of a multi-step Bioinformatics analysis workflow using Python. It improves reproducibility, reduces manual work and organises intermediate and final analysis results.
