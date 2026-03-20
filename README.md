# lncRNA Prediction Pipeline

## Overview
Pipeline to identify high-confidence lncRNAs using CNCI, CPC2, CPAT, and PLEK.

## Workflow
1. Run prediction tools
2. Classify CPAT output
3. Generate Venn & UpSet plots
4. Extract consensus lncRNAs

## Usage

```bash
bash workflows/run_pipeline.sh
python scripts/run_cpat_classification.py
python scripts/upset_analysis.py
Rscript scripts/venn_analysis.R
