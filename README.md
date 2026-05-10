# DNA Nucleotide Count Web App

A simple bioinformatics web app that counts the nucleotide composition of a DNA sequence.

## Features
- Accepts plain or FASTA format DNA sequences
- Counts A, T, G, C nucleotides
- Displays results as dictionary, text, dataframe and bar chart

## How to use
1. Enter or paste a DNA sequence in the input box
2. Click **Search** to analyze
3. Click **Clear** to reset

## Example input
\>DNA Query 1
ATGCGATACGCTTACGCTACGATCGATCGATCGATCG

## Installation
```bash
pip install -r requirements.txt
```

## Run the app
```bash
streamlit run dna_app.py
```

## Built with
- Python
- Streamlit
- Pandas
- Altair
