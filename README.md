# OpenEval corpus

Saved model outputs for 16,092 eLife manuscripts. To reproduce the figures
and tables, start with [OpenEval reproducibility](https://github.com/OpenEvalProject/openeval-reproducibility).
You do not need to run a model or load the website database.

## Select a paper

Use the [version manifest](https://github.com/OpenEvalProject/openeval-reproducibility/blob/main/data/revised/cohort.tsv)
to choose one version per article. The directory tree includes other versions.
For example, the selected versions of eLife 60151 and 78908 are both v3.

Under `manuscripts/<manuscript_id>/<version>/`:

- `manuscript.md` and `manuscript_metadata.json` contain the text and metadata.
- `claims.json` lists the extracted claims. `eval_llm.json` groups the claims
  into results and records OpenEval's assessments.
- `metrics_extract.json` and `metrics_eval_openeval.json` record usage and time.
- `reviews.md` contains published review text when available.

Claim and result identifiers are local to a manuscript version. Results
from different evaluations may reuse an identifier for different findings.

## Compare OpenEval with peer review

Of the 2,492 benchmark papers, 2,210 have complete comparisons using
manuscript text in the peer interpretation. The other 13,600 papers in the
full cohort contribute to the OpenEval-only analysis.

Use [peer-manuscript-v1](revisions/peer-manuscript-v1/) for the 2,210
comparisons. **The top-level peer and comparison files are the earlier run.**
To assemble the correct seven files per version in a new directory, run
from this repository's root:

```sh
python3 revisions/peer-manuscript-v1/materialize.py --output ../openeval-retained
```

The script checks each file against the [manifest](revisions/peer-manuscript-v1/manifest.tsv)
and refuses to overwrite an existing directory. To verify without copying,
omit `--output ../openeval-retained`.

## Other files

[cllm](https://github.com/OpenEvalProject/cllm) generated the evaluations.
[jats](https://github.com/OpenEvalProject/jats) converted eLife article XML.
The database and batch scripts support corpus processing. The [archive](archive/)
holds historical analyses and plots. Neither is needed to reproduce the paper
from saved outputs. Article and review material retains its original license.
