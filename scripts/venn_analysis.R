library(VennDiagram)

cpc2 <- read.table("results/cpc2/CPC2_output.txt", header=TRUE, sep="\t")
plek <- read.table("results/plek/PLEK_output.txt", header=FALSE, sep="\t")
cnci <- read.table("results/cnci/CNCI.index.txt", header=TRUE, sep="\t")
cpat <- read.table("results/cpat/CPAT_classified_transcripts.tsv", header=TRUE, sep="\t")

cpc2_ids <- cpc2[cpc2[,8]=="noncoding",1]
plek_ids <- sub(">", "", plek[plek$V1=="Non-coding","V3"])
cnci_ids <- cnci[cnci[,2]=="noncoding",1]
cpat_ids <- cpat[cpat$Type=="Non-coding","seq_ID"]

venn.plot <- venn.diagram(
  x = list(CNCI=cnci_ids, CPC2=cpc2_ids, PLEK=plek_ids, CPAT=cpat_ids),
  filename = NULL,
  fill = c("red","blue","green","purple"),
  alpha = 0.5
)

png("results/lncRNA_venn.png", width=3000, height=3000, res=500)
grid.draw(venn.plot)
dev.off()
