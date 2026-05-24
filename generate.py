#!/usr/bin/env python3
"""Generate OSB workloads with varying text/numeric field distributions. 10M docs each."""

import gzip
import json
import os
import random
import string
import sys
import time
import numpy as np

TARGET_DOCS = 10_000_000
BASE_DIR = "/Users/rayshrey/osb-workloads"
BASE_TS = 1704067200000  # 2024-01-01 00:00:00 UTC epoch millis

# Import field generators from separate module
from field_generators import generate_numeric_fields, generate_text_fields

DISTRIBUTIONS = [
    ("dist-000-100", 0, 100),
    ("dist-010-090", 10, 90),
    ("dist-025-075", 25, 75),
    ("dist-050-050", 50, 50),
    ("dist-075-025", 75, 25),
    ("dist-090-010", 90, 10),
    ("dist-100-000", 100, 0),
]


def generate_document(doc_idx, rng, num_text, num_numeric):
    ts = BASE_TS + doc_idx * 50 + int(rng.integers(0, 50))
    doc = {}
    # @timestamp is ALWAYS present (mandatory field #0)
    doc["@timestamp"] = int(ts)
    if num_numeric > 0:
        generate_numeric_fields(doc, doc_idx, rng, ts, num_numeric)
    if num_text > 0:
        generate_text_fields(doc, rng, num_text)
    return doc


def run_generation(name, num_text, num_numeric):
    out_dir = os.path.join(BASE_DIR, name)
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, "documents.json.gz")

    print(f"\n{'='*60}")
    print(f"Generating {name}: {num_text} text / {num_numeric} numeric fields")
    print(f"Target: {TARGET_DOCS:,} docs -> {out_file}")
    print(f"{'='*60}")

    rng = np.random.default_rng(42)
    random.seed(42)

    start_time = time.time()
    with gzip.open(out_file, "wt", compresslevel=6) as f:
        for i in range(TARGET_DOCS):
            doc = generate_document(i, rng, num_text, num_numeric)
            f.write(json.dumps(doc, separators=(',', ':')) + "\n")
            if (i + 1) % 500000 == 0:
                elapsed = time.time() - start_time
                rate = (i + 1) / elapsed
                eta = (TARGET_DOCS - i - 1) / rate
                print(f"  {i+1:,}/{TARGET_DOCS:,} docs | {rate:.0f} docs/s | ETA: {eta/60:.1f} min")

    final_size = os.path.getsize(out_file)
    elapsed = time.time() - start_time
    print(f"Done: {TARGET_DOCS:,} docs | {final_size/(1024**3):.3f} GB compressed | {elapsed/60:.1f} min")

    # Write metadata
    with open(os.path.join(out_dir, "meta.json"), "w") as mf:
        json.dump({"document_count": TARGET_DOCS, "compressed_bytes": final_size}, mf)


def main():
    if len(sys.argv) > 1:
        # Generate specific workload by name
        target = sys.argv[1]
        for name, nt, nn in DISTRIBUTIONS:
            if name == target:
                run_generation(name, nt, nn)
                return
        print(f"Unknown workload: {target}")
        print(f"Available: {[d[0] for d in DISTRIBUTIONS]}")
        sys.exit(1)
    else:
        # Generate all
        for name, nt, nn in DISTRIBUTIONS:
            run_generation(name, nt, nn)


if __name__ == "__main__":
    main()
