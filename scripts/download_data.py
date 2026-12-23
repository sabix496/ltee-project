from pathlib import Path
import sys

EXPECTED = [
    "SRR2584863_1.trim.sub.fastq",
    "SRR2584863_2.trim.sub.fastq",
    "SRR2584866_1.trim.sub.fastq",
    "SRR2584866_2.trim.sub.fastq",
    "SRR2589044_1.trim.sub.fastq",
    "SRR2589044_2.trim.sub.fastq",
]

fastq_dir = Path("data/raw/fastq")
missing = [name for name in EXPECTED if not (fastq_dir / name).is_file()]

if missing:
    print(f"Missing FASTQ files in {fastq_dir}: {', '.join(missing)}", file=sys.stderr)
    sys.exit(1)

print(f"All {len(EXPECTED)} FASTQ files present in {fastq_dir}. Skipping download.")
