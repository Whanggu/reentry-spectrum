#!/usr/bin/env bash
# Reproduces every table and figure. Approximate times on a 4-core laptop are given per step.
set -euo pipefail
cd "$(dirname "$0")"
D=data
bash data/download_data.sh                                                      # ~5 min
python scripts/reentry_v2.py $D results/res_small.csv elegans platynereis ciona "larva brain" rat macaque  # ~5 min
python scripts/reentry_v2.py $D results/res_big.csv flywire microns            # ~40 min (20 nulls each)
python scripts/transformer_graph.py results/res_transformer.csv                # ~2 min
python scripts/sensitivity.py $D results/res_sensitivity.csv                   # ~20 min
python scripts/connectome_downward.py $D results/res_downward_v2.csv 10        # ~15 min
python scripts/downward_sensitivity.py $D results/res_downward_sens.csv       # g/T sensitivity, ~10 min
python scripts/llm_reentry.py results/res_llm_reentry.csv \
    EleutherAI/pythia-160m@main EleutherAI/pythia-160m@step0                   # ~25 min (downloads models)
python scripts/llm_reentry.py results/res_llm_reentry_large.csv --n_prompts 6 --alphas 1.0 \
    EleutherAI/pythia-410m@main EleutherAI/pythia-410m@step0 EleutherAI/pythia-1b@main   # ~40 min
python scripts/make_fig.py                                                     # Figure 1 + Table 1 csv
python scripts/make_fig23.py                                                   # Figures 2 and 3
