import pandas as pd
import matplotlib.pyplot as plt
from upsetplot import from_contents, plot

def read_cnci(file):
    df = pd.read_csv(file, sep="\t")
    return set(df[df["index"]=="noncoding"]["Transcript ID"])

def read_cpc2(file):
    df = pd.read_csv(file, sep="\t")
    return set(df[df["label"]=="noncoding"]["#ID"])

def read_plek(file):
    df = pd.read_csv(file, sep="\t", header=None,
                     names=["label","score","id"])
    return set(df[df["label"]=="Non-coding"]["id"].str.replace(">",""))

def read_cpat(file):
    df = pd.read_csv(file, sep="\t")
    return set(df[df["Type"]=="Non-coding"]["seq_ID"])

cnci = read_cnci("results/cnci/CNCI.index.txt")
cpc2 = read_cpc2("results/cpc2/CPC2_output.txt")
plek = read_plek("results/plek/PLEK_output.txt")
cpat = read_cpat("results/cpat/CPAT_classified_transcripts.tsv")

print("Counts:")
print(len(cnci), len(cpc2), len(plek), len(cpat))

intersection = cnci & cpc2 & plek & cpat

with open("results/lncRNA_all_tools.txt","w") as f:
    for i in sorted(intersection):
        f.write(i+"\n")

print("High confidence:", len(intersection))

contents = {
    "CNCI": cnci,
    "CPC2": cpc2,
    "PLEK": plek,
    "CPAT": cpat
}

data = from_contents(contents)

plot(data)
plt.savefig("results/lncRNA_upset_plot.png", dpi=300)
plt.savefig("results/lncRNA_upset_plot.pdf")
