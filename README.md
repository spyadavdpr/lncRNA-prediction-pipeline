# lncRNA Prediction Pipeline

## Overview

Identifying long non-coding RNAs (lncRNAs) from transcriptome data is a critical step in understanding gene regulation and functional genomics. However, individual prediction tools often produce variable results.

This repository provides a **robust and reproducible pipeline** that integrates multiple coding potential prediction tools to improve reliability. By combining predictions from **CNCI, CPC2, CPAT, and PLEK**, the pipeline identifies **high-confidence lncRNAs through consensus analysis**.

---

## Workflow

The pipeline follows a simple and logical sequence:

1. **Input**: Transcript FASTA file
2. **Coding potential prediction** using:

   * CNCI
   * CPC2
   * CPAT
   * PLEK
3. **CPAT classification** based on coding probability
4. **Integration of results** across all tools
5. **Visualization**:

   * Venn diagram
   * UpSet plot
6. **Final output**:

   * High-confidence lncRNAs (common across all tools)

---

## Installation

Clone the repository and install dependencies:

```bash
git clone https://github.com/spyadavdpr/lncRNA-prediction-pipeline.git
cd lncRNA-prediction-pipeline
pip install -r requirements.txt
```

> Ensure that CNCI, CPC2, CPAT, and PLEK are installed and accessible in your environment.

---

## Usage

Run the pipeline step-by-step:

```bash
# Step 1: Run prediction tools
bash workflows/run_pipeline.sh

# Step 2: Classify CPAT results
python scripts/run_cpat_classification.py

# Step 3: Generate UpSet plot and extract consensus lncRNAs
python scripts/upset_analysis.py

# Step 4: Generate Venn diagram
Rscript scripts/venn_analysis.R
```

---

## Outputs

The pipeline generates:

* **lncRNA_all_tools.txt**
  → High-confidence lncRNAs (predicted by all four tools)

* **lncRNA_prediction_summary.tsv / .csv**
  → Presence/absence matrix across tools

* **Visualization files**:

  * Venn diagram
  * UpSet plot
  * CPAT probability distribution

---

## Methodology

Each tool contributes a different perspective on coding potential:

* **CNCI**: Evaluates intrinsic sequence composition
* **CPC2**: Uses machine learning (SVM-based classifier)
* **CPAT**: Logistic regression model (cutoff = 0.364)
* **PLEK**: k-mer based prediction approach

To improve prediction confidence, the final lncRNA set is defined as:

> **Transcripts classified as non-coding by all four tools**

This consensus-based strategy reduces false positives and enhances reliability.

---

## Reproducibility

* Modular and well-structured scripts
* Relative paths for portability
* Example input data included
* Clear step-by-step execution

---

## Repository Structure

```
lncRNA-prediction-pipeline/
│── data/                # Example input data
│── results/             # Output files (generated)
│── scripts/             # Analysis scripts
│── workflows/           # Pipeline execution script
│── docs/                # Methodology details
│── requirements.txt     # Python dependencies
│── README.md
│── LICENSE
```

---

## License

This project is licensed under the **MIT License**.

---

## Citation

If you use this pipeline in your research, please cite:

```
[Your Name et al., Year]
Title of your paper
Journal / Preprint
```

---

## Acknowledgment

This pipeline integrates widely used open-source tools developed by the scientific community. We acknowledge the authors of CNCI, CPC2, CPAT, and PLEK for their contributions.

---

## Final Note

This repository is designed to be **simple to use, scientifically sound, and fully reproducible**, making it suitable for both research applications and publication support.

