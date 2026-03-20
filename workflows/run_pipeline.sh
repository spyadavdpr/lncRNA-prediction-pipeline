#!/bin/bash

mkdir -p results/cnci results/cpc2 results/cpat results/plek

FASTA="data/example/example_transcripts.fasta"

# CNCI
python CNCI.py -f $FASTA -o results/cnci -p 10 -m ve

# CPC2
python CPC2.py -i $FASTA -o results/cpc2

# CPAT
cpat -g $FASTA -d model.RData -x hexamer.tsv -o results/cpat

# PLEK
python PLEK.py -fasta $FASTA -out results/plek

echo "All tools executed"
