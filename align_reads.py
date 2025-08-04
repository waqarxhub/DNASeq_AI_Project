# align_reads.py

# ✅ Simulated DNA sequence alignment
reference = ""
with open("reference.fasta", "r") as ref_file:
    for line in ref_file:
        if not line.startswith(">"):
            reference += line.strip()

alignments = []
with open("sample_reads.fastq", "r") as reads_file:
    lines = reads_file.readlines()
    for i in range(0, len(lines), 4):
        read_id = lines[i].strip()
        sequence = lines[i+1].strip()
        
        # Fake alignment: check if read exists in reference
        position = reference.find(sequence)
        if position != -1:
            alignments.append((read_id, sequence, position))
        else:
            alignments.append((read_id, sequence, "Not Found"))

# ✅ Output the results
print("\n🧬 Alignment Results:")
for aln in alignments:
    print(f"{aln[0]} aligned at position {aln[2]}")
