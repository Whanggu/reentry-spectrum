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

# --- Revision analyses (reviewer response) ---
python scripts/revision_nulls_coarse.py small   results/rev_small.csv      # strength/binary/weight-shuffle nulls + coarse-graining, ~15 min
python scripts/revision_nulls_coarse.py flywire results/rev_flywire.csv    # ~40 min
python scripts/revision_nulls_coarse.py microns results/rev_microns.csv    # ~40 min
python scripts/revision_transformer_graphs.py results/rev_transformer_graphs.csv
python scripts/llm_feedback_control.py results/rev_llm_feedback.csv         # continuous-feedback positive control, ~10 min
python -c "import pandas as pd; pd.concat([pd.read_csv(f'results/rev_{p}.csv') for p in ('small','flywire','microns')]).to_csv('results/rev_nulls_coarse_all.csv', index=False)"
python scripts/make_fig1_v2.py

# --- Second revision (null diagnostics, statistics, Figure 4, supplementary material) ---
python scripts/revision2_null_diagnostics.py small     # swap acceptance, edge overlap, strength error, F0 convergence (~2 min)
python scripts/revision2_null_diagnostics.py coarse    # coarse-grained graphs (~5 min)
python scripts/revision2_null_diagnostics.py flywire   # ~2 min
python scripts/revision2_null_diagnostics.py microns   # ~3 min
python scripts/revision2_dense_convergence.py          # dense areal-scale graphs, up to 200 swaps per edge (~15 min)
python scripts/revision2_permutation.py                # exact one-sided permutation tests
python scripts/make_fig1_v3.py; python scripts/make_fig4.py; python scripts/make_figS1.py
python scripts/make_supplement.py                      # supplementary/supplementary_material.md (pandoc -> docx/pdf)
