# Manuscript-conditioned peer-review results

This release contains the two corrected outputs for each of the **2,210
retained eLife manuscripts** in the OpenEval peer-review benchmark. The
interpreter received the selected manuscript Markdown, its extracted claims,
the published reviews and the manuscript figures. The comparator used the
original OpenEval evaluation and the new peer interpretation. Claim extraction
and OpenEval evaluation were not repeated.

- `manuscripts/<id>/<version>/eval_peer.json`: results identified in the
  reviews, their claim IDs and inferred evaluations.
- `manuscripts/<id>/<version>/cmp.json`: the comparison of those results
  against the manuscript's existing OpenEval results.
- [manifest.tsv](manifest.tsv): paper IDs, versions and SHA-256 digests of
  all seven input/output files, plus the two archived generation request
  digests. The request digests identify those requests; they are not API calls.

The top-level `manuscripts/` tree preserves the original run. The five
unchanged files for each version (manuscript, reviews, claims, OpenEval
results and metadata) match corpus commit
`17e0cabd0875f206b220214d6312e25387b755b7`. Use the release outputs, not
the historical peer and comparison JSON, when reproducing the revised paper.
There are 35,178 paired result comparisons; 28,095 received matching labels.

## Use the saved results

From the repository root, verify the files or assemble a directory for analysis.
Both commands use only Python 3's standard library, with no network or model calls:

```sh
python3 revisions/peer-manuscript-v1/materialize.py
python3 revisions/peer-manuscript-v1/materialize.py --output ../openeval-retained
```

The second command creates a new directory with
`<id>/<version>/{manuscript.md,reviews.md,claims.json,eval_llm.json,manuscript_metadata.json,eval_peer.json,cmp.json}`.
It refuses to overwrite an existing destination. This is the corpus layout
accepted by `analysis/paper/rebuild_benchmark.py` in the
[paper analysis repository](https://github.com/OpenEvalProject/openeval-reproducibility).

## Generation

The peer-interpreter fix and offline tests are in
[cllm at b30fab0](https://github.com/OpenEvalProject/cllm/commit/b30fab02ca2ada88172fa5ecc091cecddf599fa4).
The rerun used `claude-sonnet-4-5-20250929`. A new generation is not expected
to reproduce identical responses. Figure URLs may also change: archived figure
bytes were used for offline request checks, and some unavailable image URLs
were resolved through the source article's figure assets. The original
provider payloads and image caches are not required to analyze these outputs.
