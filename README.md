# Mapper Evaluation

Code, numerical results, and figures for evaluating Mapper algorithms through
stability, local cluster quality, and topological agreement.

## Install

Use Python 3.12. From this directory:

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r code/requirements.txt
python -m pip install -e . --no-deps
```

Installation requires access to the listed Python dependencies. The analysis
commands use the bundled inputs and do not require another project checkout.

Check package integrity with `python -B code/check_package.py`. Dependency pins
and format identifiers are retained where needed for reproducibility.

## Reproduce figures and summaries

```sh
python -B code/reproduction/regenerate_all.py --output-dir ../mapper-results
```

This generates all seven manuscript figures in PDF, PNG, and SVG, computes the
Swiss perturbation, cluster-quality/topology, failure-count, and Wasserstein
summaries, and checks representative Conventional Mapper, fuzzy-cover Mapper,
and Ball Mapper constructions against the bundled results. Generated files go
into the chosen output directory.

To run the Axis-I experiments and interaction analysis from their inputs:

```sh
PYTHONPATH=src python -B code/reproduction/recompute_axis1.py \
  --phase all --output-root ../mapper-axis1-results
```

This command is computationally more expensive. Use `--phase c1`, `c4`,
`conventional`, `track-c`, or `c7` to select one analysis.

## Contents and scope

- `src/mapper_framework/`: Mapper implementations and evaluation functions.
- `code/`: reproduction scripts and the interaction-analysis configuration.
- `outputs/evidence/`: numerical results and construction records.
- `outputs/derived/`: summary statistics and FCM solver-sensitivity results.
- `outputs/inputs/`: replay plans, Ball Mapper point orders, and the Digits artifact.
- `manuscript/figures/`: seven figures and their plotted-data summaries.

The figures and derived analyses can be regenerated from the bundled evidence.
The construction replay covers representative cases, and the Axis-I command
covers its listed experiments; these commands do not rerun every experiment
represented in the evidence files. The FCM solver-sensitivity results are included
as numerical outputs. The paper source is not included.

Local quality scores are conditional on eligible pullbacks. Common-cover
distances require matching observation identities and a shared indexed cover.
Graph and nerve homology are distinct outputs. Statistical conclusions apply
to the stated finite experimental designs; retain failure and eligibility
records when interpreting the numerical results.
# A-three-axis-evaluation-of-mapper
