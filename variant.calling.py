# variant_calling.py

# Load reference genome
with open("reference.fasta", "r") as f:
    reference = ''.join([line.strip() for line in f if not line.startswith(">")])

# Simulated read alignments
reads = [
    ("@read1", "ATCGTAGCTAGCTACGATCG"),
    ("@read2", "CTAGCTACGATCGTACGTAG"),
    ("@read3", "CTACGATCGTACGTAGCTAG")  # Intentional mismatch
]

variants = []

for read_id, read_seq in reads:
    pos = reference.find(read_seq)
    if pos == -1:
        # Try aligning with mismatch check
        for i in range(len(reference) - len(read_seq)):
            mismatch_count = 0
            for j in range(len(read_seq)):
                if reference[i + j] != read_seq[j]:
                    mismatch_count += 1
            if mismatch_count <= 1:
                # Record as potential SNP
                for j in range(len(read_seq)):
                    ref_base = reference[i + j]
                    read_base = read_seq[j]
                    if ref_base != read_base:
                        variants.append({
                            "read": read_id,
                            "position": i + j,
                            "ref": ref_base,
                            "alt": read_base
                        })
                break

# ✅ Print variant (SNP) info
print("\n🧬 Detected Variants (SNPs):")
if not variants:
    print("No variants found.")
else:
    for var in variants:
        print(f"{var['read']} | Pos: {var['position']} | {var['ref']} ➡ {var['alt']}")
