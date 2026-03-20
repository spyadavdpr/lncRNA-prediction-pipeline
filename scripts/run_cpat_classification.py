#!/usr/bin/env python3

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

input_file = "results/cpat/CPAT_output.ORF_prob.best.tsv"

df = pd.read_csv(input_file, sep="\t")

threshold = 0.364
df["Type"] = df["Coding_prob"].apply(lambda x: "Coding" if x >= threshold else "Non-coding")

df.to_csv("results/cpat/CPAT_classified_transcripts.tsv", sep="\t", index=False)

print("Saved classified transcripts")

plt.figure(figsize=(10,6))
sns.histplot(data=df, x="Coding_prob", hue="Type", bins=50)

plt.savefig("results/cpat/CPAT_distribution.png", dpi=300)
print("Saved plot")
