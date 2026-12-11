# A reentry spectrum across nervous systems and language models

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25074961.svg)](https://doi.org/10.5281/zenodo.25074961)

Code and results for the manuscript *A reentry spectrum across nervous systems and language models: benchmarking theory-derived indicators of consciousness* (in preparation for *Neuroscience of Consciousness*) by Jong Seok Bae, Department of Neurology, Kangdong Sacred Heart Hospital, Hallym University College of Medicine, Seoul, Republic of Korea.

The analysis applies the same reentry measures (reciprocity, trophic incoherence, backward share of weight, perturbation spread) to nine public connectomes and to decoder-only transformers, and runs causal perturbation experiments in Pythia language models. Everything runs on a laptop (tested with 4 CPU cores, 16 GB RAM, no GPU).

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
bash run_all.sh          # downloads data, reruns all analyses, redraws figures (about 4 h)
```

The precomputed outputs used in the manuscript are already in `results/` and `figures/`, so `python scripts/make_fig1_v2.py` and `python scripts/make_fig23.py` redraw the figures without rerunning the analyses.

## Contents

| Path | What it does | Paper |
| --- | --- | --- |
| `data/download_data.sh` | Downloads the connectomes from Netzschleuder | Methods, Table of datasets |
| `scripts/reentry_v2.py` | Reciprocity, strongly connected component, spectral radius, trophic incoherence F0, backward share; degree-preserving nulls | Table 1, Figure 1 |
| `scripts/transformer_graph.py` | Component-level wiring graph of transformers, scored with the same measures | Table 1 |
| `scripts/sensitivity.py` | Ten sensitivity variants (edge types, thresholds, node sets) | Table 2 |
| `scripts/connectome_downward.py` | Linear perturbation spread on each connectome | Figure 2 |
| `scripts/llm_reentry.py` | Residual-stream perturbations in Pythia under teacher forcing and free generation; PCI-like index | Figure 3 |
| `scripts/revision_nulls_coarse.py` | Degree+strength-preserving, weight-shuffled and binary nulls; coarse-graining to cell classes, types, neuropils and spatial bins | Table 3, Figure 1b |
| `scripts/revision_transformer_graphs.py` | Autoregressive-edge weight sensitivity, layer-level graphs, looped-transformer and hierarchical-RNN controls | Results, Figure 1a |
| `scripts/llm_feedback_control.py` | Positive control: Pythia-160M with soft-token or hidden-state feedback, teacher-forced | Results |
| `scripts/downward_sensitivity.py` | Gain and horizon sensitivity of the perturbation-spread ratio | Results |
| `scripts/make_fig1_v2.py`, `scripts/make_fig23.py` | Figure 1 (revised), Figures 2 and 3 | Figures |
| `scripts/make_fig.py` | Original Figure 1 and the Table 1 csv | |
| `scripts/revision2_null_diagnostics.py`, `scripts/revision2_dense_convergence.py` | Second revision: swap acceptance, original-edge overlap, strength-preservation error and F0 convergence of the constrained nulls | Table S1, Figure S1 |
| `scripts/revision2_permutation.py` | Exact one-sided permutation tests over datasets and species | Statistics, Table S4 |
| `scripts/make_fig1_v3.py`, `scripts/make_fig4.py`, `scripts/make_figS1.py` | Figure 1 (second revision), Figure 4 (positive control), Figure S1 | Figures |
| `scripts/make_supplement.py` | Supplementary Tables S1–S6 and Figure S1 | `supplementary/` |
| `results/` | All result tables as csv | |
| `figures/` | Figures as PNG | |

## Data sources

All connectomes are redistributed by the Netzschleuder repository (T. P. Peixoto, https://networks.skewed.de) from the original releases: Cook et al. 2019 (*C. elegans*), Verasztó et al. 2025 (*Platynereis*), Ryan et al. 2016 (*Ciona*), Winding et al. 2023 (*Drosophila* larva), Dorkenwald et al. 2024 and Schlegel et al. 2024 (FlyWire v783), MICrONS Consortium 2025 (mouse V1, v1412), Bota et al. 2012 (rat BAMS), Markov et al. 2014 (macaque). Please cite the original papers when using these data. Pythia models are from EleutherAI via Hugging Face.

## Notes

- Random seeds are fixed (`numpy` seed 0 for nulls, 1 for perturbation sources, 7 for the revision nulls, 11 for the null diagnostics; `torch` generator seed 0), so reruns reproduce the published numbers up to floating-point differences.
- FlyWire and MICrONS nulls use 20 rewired networks with 3 swap attempts per edge; smaller graphs use 50 to 100 nulls with 10 attempts per edge.

## License

Code: MIT (see `LICENSE`). Data remain under the terms of their original releases.
