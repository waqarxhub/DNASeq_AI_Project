# create_reads.py

# ✅ This script creates a FASTQ file with sample reads
with open("sample_reads.fastq", "w") as f:
    f.write("@read1\n")
    f.write("ATCGTAGCTAGCTACGATCG\n")
    f.write("+\n")
    f.write("IIIIIIIIIIIIIIIIIIII\n")
    
    f.write("@read2\n")
    f.write("TAGCTACGATCGTACGTAGC\n")
    f.write("+\n")
    f.write("IIIIIIIIIIIIIIIIIIII\n")

print("✅ sample_reads.fastq created successfully!")
