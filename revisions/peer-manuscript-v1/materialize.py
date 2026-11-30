"""Verify the retained peer-review dataset and optionally assemble a standalone copy."""

import argparse
import csv
import hashlib
import os
from pathlib import Path
import re
import tempfile

HERE = Path(__file__).resolve().parent
CORPUS = HERE.parents[1] / "manuscripts"
BASE = ("manuscript.md", "reviews.md", "claims.json", "eval_llm.json", "manuscript_metadata.json")
CORRECTED = ("eval_peer.json", "cmp.json")
MANIFEST_SHA256 = "fb80d45b562831e757b9def78d43eca876f278f73082c1e15ef72e9221dfbb76"


def collect(corpus, output=None):
    manifest = HERE / "manifest.tsv"
    if hashlib.sha256(manifest.read_bytes()).hexdigest() != MANIFEST_SHA256:
        raise ValueError("Release manifest checksum mismatch")
    with manifest.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    seen = set()
    for row in rows:
        paper, version = row["manuscript_id"], row["version"]
        if not re.fullmatch(r"elife-[0-9]+", paper) or not re.fullmatch(r"v[1-9][0-9]*", version):
            raise ValueError("Invalid manuscript ID or version")
        if paper in seen:
            raise ValueError(f"Duplicate manuscript: {paper}")
        seen.add(paper)
        for name in BASE + CORRECTED:
            relative = Path(paper, version, name)
            root = HERE / "manuscripts" if name in CORRECTED else corpus
            source = root / relative
            data = source.read_bytes()
            if hashlib.sha256(data).hexdigest() != row[name + "_sha256"]:
                raise ValueError(f"Checksum mismatch: {source}")
            if output is not None:
                target = output / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open("xb") as stream:
                    stream.write(data)
    if len(seen) != 2210:
        raise ValueError(f"Expected 2210 manuscripts; got {len(seen)}")
    return len(seen)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corpus", type=Path, default=CORPUS, help="base manuscripts directory")
    parser.add_argument("--output", type=Path, help="create this new directory after verification")
    args = parser.parse_args()
    if args.output is None:
        count = collect(args.corpus)
    else:
        dest = args.output.absolute()
        if os.path.lexists(dest):
            parser.error("--output must not already exist")
        if not dest.parent.is_dir():
            parser.error("parent of --output must exist")
        with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
            staged = Path(tmp) / "manuscripts"
            count = collect(args.corpus, staged)
            if os.path.lexists(dest):
                raise FileExistsError(dest)
            staged.rename(dest)
    print(f"Verified {count:,} manuscript versions ({count * 7:,} files).")
    if args.output:
        print(f"Assembled corrected inputs in {args.output}")


if __name__ == "__main__":
    main()
