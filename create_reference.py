# create_reference.py

# ✅ This script creates a FASTA file for DNA reference
with open("reference.fasta", "w") as f:
    f.write(">chr1\n")
    f.write("ATCGTAGCTAGCTACGATCGTACGTAGCTAGCTAGCTAGCTAGCTAGC")

print("✅ reference.fasta file has been created successfully!")
