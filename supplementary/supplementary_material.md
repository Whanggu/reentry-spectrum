# Supplementary material

**A reentry spectrum across nervous systems and language models: benchmarking theory-derived indicators of consciousness**

Jong Seok Bae

## Table S1. Diagnostics of the degree-preserving and degree- and strength-preserving nulls

One to three replicate nulls per row (one for FlyWire and MICrONS neurons). Accepted: share of attempted swaps that were carried out. Original edges kept: share of the observed directed edges still present at the end. In-strength error: relative difference between each node's in-strength in the null and in the observed graph (out-strength is kept exactly by both nulls). Strength-preserving swaps used classes of identical weight when a network had at most 200 distinct weight values and 50 quantile classes otherwise, with the original weights unchanged; strengths are then kept only approximately.

| Network | Null | Nodes | Edges | Density | Swaps per edge | Accepted | Original edges kept | Distinct weights | In-strength error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C. elegans hermaphrodite | degree | 335 | 3793 | 0.034 | 20 | 83.2% | 8.9% | 63 | out-strength exact; in-strength median 47% |
| C. elegans hermaphrodite | strength | 335 | 3793 | 0.034 | 20 | 81.5% | 11.0% | 63 | exact |
| C. elegans male | degree | 559 | 5246 | 0.017 | 20 | 89.0% | 6.0% | 97 | out-strength exact; in-strength median 47% |
| C. elegans male | strength | 559 | 5246 | 0.017 | 20 | 87.1% | 8.0% | 97 | exact |
| Platynereis larva | degree | 2675 | 14066 | 0.002 | 20 | 97.4% | 1.4% | 39 | out-strength exact; in-strength median 35% |
| Platynereis larva | strength | 2675 | 14066 | 0.002 | 20 | 96.9% | 1.7% | 39 | exact |
| Ciona larva | degree | 205 | 2854 | 0.068 | 20 | 68.7% | 17.0% | 117 | out-strength exact; in-strength median 54% |
| Ciona larva | strength | 205 | 2854 | 0.068 | 20 | 65.2% | 22.0% | 117 | exact |
| Drosophila larva | degree | 2952 | 110140 | 0.013 | 20 | 93.7% | 3.4% | 90 | out-strength exact; in-strength median 33% |
| Drosophila larva | strength | 2952 | 110140 | 0.013 | 20 | 93.6% | 3.6% | 90 | exact |
| Rat brain (areal) | degree | 493 | 33011 | 0.136 | 20 | 1.5% | 86.7% | 9 | out-strength exact; in-strength median 5% |
| Rat brain (areal) | strength | 493 | 33011 | 0.136 | 20 | 2.4% | 87.7% | 9 | exact |
| Macaque cortex (areal) | degree | 29 | 536 | 0.660 | 20 | 5.7% | 76.2% | 455 | out-strength exact; in-strength median 68% |
| Macaque cortex (areal) | strength | 29 | 536 | 0.660 | 20 | 5.2% | 78.6% | 455 | median 4.6%, max 498% |
| C. elegans hermaphrodite (cell classes) | degree | 155 | 1952 | 0.082 | 20 | 65.6% | 19.4% | 112 | out-strength exact; in-strength median 56% |
| C. elegans hermaphrodite (cell classes) | strength | 155 | 1952 | 0.082 | 20 | 62.2% | 23.1% | 112 | exact |
| C. elegans male (cell classes) | degree | 222 | 2412 | 0.049 | 20 | 72.4% | 15.8% | 159 | out-strength exact; in-strength median 60% |
| C. elegans male (cell classes) | strength | 222 | 2412 | 0.049 | 20 | 67.3% | 20.3% | 159 | exact |
| Platynereis larva (cell classes) | degree | 254 | 2677 | 0.042 | 20 | 57.5% | 23.9% | 100 | out-strength exact; in-strength median 73% |
| Platynereis larva (cell classes) | strength | 254 | 2677 | 0.042 | 20 | 58.2% | 27.1% | 100 | exact |
| Ciona larva (cell classes) | degree | 52 | 359 | 0.135 | 20 | 39.2% | 36.4% | 120 | out-strength exact; in-strength median 81% |
| Ciona larva (cell classes) | strength | 52 | 359 | 0.135 | 20 | 29.1% | 55.2% | 120 | exact |
| Drosophila larva (cell classes) | degree | 93 | 3406 | 0.398 | 20 | 17.0% | 58.2% | 463 | out-strength exact; in-strength median 66% |
| Drosophila larva (cell classes) | strength | 93 | 3406 | 0.398 | 20 | 17.1% | 59.0% | 463 | median 1.9%, max 111% |
| Drosophila adult (FlyWire) [home neuropil] | degree | 78 | 3275 | 0.545 | 20 | 3.7% | 78.9% | 1715 | out-strength exact; in-strength median 59% |
| Drosophila adult (FlyWire) [home neuropil] | strength | 78 | 3275 | 0.545 | 20 | 4.3% | 79.7% | 1715 | median 1.4%, max 390% |
| Mouse V1 (MICrONS) [type x 100-um bin] | degree | 189 | 27325 | 0.769 | 20 | 2.5% | 83.9% | 2542 | out-strength exact; in-strength median 23% |
| Mouse V1 (MICrONS) [type x 100-um bin] | strength | 189 | 27325 | 0.769 | 20 | 2.7% | 84.0% | 2542 | median 0.6%, max 56% |
| Drosophila adult (FlyWire) | degree | 134181 | 2700513 | 0.000 | 3 | 99.0% | 0.5% | 600 | out-strength exact; in-strength median 34% |
| Drosophila adult (FlyWire) | strength | 134181 | 2700513 | 0.000 | 3 | 98.9% | 0.6% | 600 | median 0.0%, max 605% |
| Mouse V1 (MICrONS) | degree | 50943 | 7463640 | 0.003 | 3 | 94.2% | 3.2% | 56 | out-strength exact; in-strength median 14% |
| Mouse V1 (MICrONS) | strength | 50943 | 7463640 | 0.003 | 3 | 94.0% | 3.3% | 56 | exact |

## Table S1b. Long-run F0 ratios (observed / null mean) for the dense areal-scale graphs

Five replicate nulls per entry. Under the degree-preserving null the ratio keeps rising with the number of swaps for the fly home-neuropil and MICrONS bin graphs; the values in Table 3 of the main text (10 swaps per edge) are therefore conservative. Under the strength-preserving null these graphs move little from the observed graph (Table S1), so ratios near 1 do not show that they are as layered as chance.

| Network | Null | 10 swaps/edge | 20 swaps/edge | 50 swaps/edge | 100 swaps/edge | 200 swaps/edge |
| --- | --- | --- | --- | --- | --- | --- |
| Drosophila adult (FlyWire) [home neuropil] | degree | 1.2 | 1.25 | 1.38 | 1.52 | 1.57 |
| Drosophila adult (FlyWire) [home neuropil] | strength | 0.99 | 1.0 | 0.99 | 1.01 | 1.01 |
| Drosophila larva [clusters] | degree | 1.06 | 1.05 | 1.06 | 1.1 | 1.1 |
| Drosophila larva [clusters] | strength | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 |
| Macaque cortex (areal) | degree | 1.73 | 1.69 | 1.7 | 1.64 | 1.61 |
| Macaque cortex (areal) | strength | 1.09 | 1.28 | 1.16 | 1.12 | 1.19 |
| Mouse V1 (MICrONS) [type x 100-um bin] | degree | 1.03 | 1.05 | 1.1 | 1.15 | 1.22 |
| Mouse V1 (MICrONS) [type x 100-um bin] | strength | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| Rat brain (areal) | degree | 1.01 | 1.01 | 1.02 | 1.03 | 1.04 |
| Rat brain (areal) | strength | 0.99 | 0.99 | 0.99 | 0.99 | 0.99 |

## Table S2. Observed values and null means ± SD

**(a) Primary degree-preserving null (Table 1 of the main text), including the largest strongly connected component (SCC, fraction of nodes).**

| Network | n nulls | Reciprocity | Largest SCC | F0 | Backward share |
| --- | --- | --- | --- | --- | --- |
| C. elegans hermaphrodite | 100 | 0.353 / 0.063 ± 0.005 | 0.821 / 0.880 ± 0.002 | 0.474 / 0.558 ± 0.010 | 0.148 / 0.189 ± 0.006 |
| C. elegans male | 100 | 0.284 / 0.036 ± 0.003 | 0.606 / 0.656 ± 0.002 | 0.413 / 0.508 ± 0.008 | 0.133 / 0.172 ± 0.005 |
| Platynereis larva (whole body) | 100 | 0.134 / 0.008 ± 0.001 | 0.634 / 0.665 ± 0.003 | 0.410 / 0.514 ± 0.004 | 0.132 / 0.177 ± 0.003 |
| Ciona tadpole larva | 100 | 0.196 / 0.110 ± 0.006 | 0.980 / 0.980 ± 0.001 | 0.513 / 0.579 ± 0.010 | 0.177 / 0.209 ± 0.008 |
| Drosophila larva brain | 50 | 0.257 / 0.025 ± 0.001 | 0.952 / 0.966 ± 0.000 | 0.634 / 0.758 ± 0.002 | 0.224 / 0.292 ± 0.002 |
| Rat whole brain (BAMS, areal) | 100 | 0.426 / 0.392 ± 0.001 | 1.000 / 1.000 ± 0.000 | 0.640 / 0.636 ± 0.002 | 0.255 / 0.246 ± 0.002 |
| Macaque cortex 29 areas (Markov FLNe) | 100 | 0.799 / 0.705 ± 0.012 | 1.000 / 1.000 ± 0.000 | 0.825 / 0.507 ± 0.046 | 0.331 / 0.175 ± 0.027 |
| Drosophila adult brain (FlyWire) | 20 | 0.140 / 0.003 ± 0.000 | 0.892 / 0.896 ± 0.000 | 0.596 / 0.683 ± 0.000 | 0.202 / 0.249 ± 0.000 |
| Mouse V1 mm3 (MICrONS, proofread) | 20 | 0.077 / 0.011 ± 0.000 | 0.996 / 0.996 ± 0.000 | 0.466 / 0.460 ± 0.000 | 0.155 / 0.152 ± 0.000 |

**(b) Alternative nulls and coarse-grained graphs (Table 3 of the main text).** Weight permutation keeps the observed topology, so reciprocity is unchanged by construction (null SD 0 up to floating-point rounding). Binary rows compare the unweighted graph with degree-preserving nulls of the unweighted graph.

| Network | Resolution | Null | n nulls | Reciprocity obs / null ± SD | F0 obs / null ± SD | Backward share obs / null ± SD |
| --- | --- | --- | --- | --- | --- | --- |
| C. elegans hermaphrodite | original | degree | 50 | 0.353 / 0.063 ± 0.005 | 0.474 / 0.558 ± 0.009 | 0.148 / 0.189 ± 0.006 |
| C. elegans hermaphrodite | original | strength | 50 | 0.353 / 0.063 ± 0.005 | 0.474 / 0.561 ± 0.006 | 0.148 / 0.186 ± 0.006 |
| C. elegans hermaphrodite | original | wperm | 50 | 0.353 / 0.353 ± 0.000 | 0.474 / 0.617 ± 0.014 | 0.148 / 0.214 ± 0.009 |
| C. elegans hermaphrodite | original | binary | 50 | 0.353 / 0.064 ± 0.005 | 0.709 / 0.771 ± 0.003 | 0.272 / 0.300 ± 0.004 |
| C. elegans hermaphrodite | cell class/cluster | degree | 50 | 0.475 / 0.143 ± 0.010 | 0.483 / 0.492 ± 0.016 | 0.151 / 0.162 ± 0.008 |
| C. elegans hermaphrodite | cell class/cluster | strength | 50 | 0.475 / 0.145 ± 0.009 | 0.483 / 0.548 ± 0.008 | 0.151 / 0.183 ± 0.008 |
| C. elegans male | original | degree | 50 | 0.284 / 0.035 ± 0.004 | 0.413 / 0.508 ± 0.008 | 0.133 / 0.171 ± 0.006 |
| C. elegans male | original | strength | 50 | 0.284 / 0.036 ± 0.003 | 0.413 / 0.506 ± 0.005 | 0.133 / 0.168 ± 0.004 |
| C. elegans male | original | wperm | 50 | 0.284 / 0.284 ± 0.000 | 0.413 / 0.476 ± 0.013 | 0.133 / 0.162 ± 0.007 |
| C. elegans male | original | binary | 50 | 0.284 / 0.036 ± 0.003 | 0.553 / 0.640 ± 0.003 | 0.208 / 0.248 ± 0.004 |
| C. elegans male | cell class/cluster | degree | 50 | 0.413 / 0.098 ± 0.007 | 0.434 / 0.468 ± 0.014 | 0.139 / 0.154 ± 0.010 |
| C. elegans male | cell class/cluster | strength | 50 | 0.413 / 0.103 ± 0.008 | 0.434 / 0.494 ± 0.007 | 0.139 / 0.162 ± 0.006 |
| Platynereis larva | original | degree | 50 | 0.134 / 0.008 ± 0.001 | 0.410 / 0.513 ± 0.004 | 0.132 / 0.176 ± 0.003 |
| Platynereis larva | original | strength | 50 | 0.134 / 0.008 ± 0.001 | 0.410 / 0.494 ± 0.002 | 0.132 / 0.171 ± 0.002 |
| Platynereis larva | original | wperm | 50 | 0.134 / 0.134 ± 0.000 | 0.410 / 0.474 ± 0.004 | 0.132 / 0.158 ± 0.003 |
| Platynereis larva | original | binary | 50 | 0.134 / 0.008 ± 0.001 | 0.547 / 0.610 ± 0.002 | 0.195 / 0.225 ± 0.002 |
| Platynereis larva | cell class/cluster | degree | 50 | 0.387 / 0.193 ± 0.007 | 0.515 / 0.585 ± 0.021 | 0.187 / 0.211 ± 0.012 |
| Platynereis larva | cell class/cluster | strength | 50 | 0.387 / 0.194 ± 0.007 | 0.515 / 0.554 ± 0.004 | 0.187 / 0.209 ± 0.005 |
| Ciona larva | original | degree | 50 | 0.196 / 0.110 ± 0.007 | 0.513 / 0.579 ± 0.011 | 0.177 / 0.211 ± 0.009 |
| Ciona larva | original | strength | 50 | 0.196 / 0.114 ± 0.007 | 0.513 / 0.549 ± 0.004 | 0.177 / 0.193 ± 0.005 |
| Ciona larva | original | wperm | 50 | 0.196 / 0.196 ± 0.000 | 0.513 / 0.633 ± 0.016 | 0.177 / 0.225 ± 0.010 |
| Ciona larva | original | binary | 50 | 0.196 / 0.112 ± 0.007 | 0.736 / 0.745 ± 0.003 | 0.280 / 0.290 ± 0.005 |
| Ciona larva | cell class/cluster | degree | 50 | 0.423 / 0.285 ± 0.020 | 0.522 / 0.390 ± 0.042 | 0.182 / 0.122 ± 0.019 |
| Ciona larva | cell class/cluster | strength | 50 | 0.423 / 0.304 ± 0.024 | 0.522 / 0.553 ± 0.005 | 0.182 / 0.179 ± 0.005 |
| Drosophila larva | original | degree | 50 | 0.257 / 0.025 ± 0.001 | 0.634 / 0.757 ± 0.002 | 0.224 / 0.292 ± 0.001 |
| Drosophila larva | original | strength | 50 | 0.257 / 0.025 ± 0.001 | 0.634 / 0.772 ± 0.001 | 0.224 / 0.298 ± 0.002 |
| Drosophila larva | original | wperm | 50 | 0.257 / 0.257 ± 0.000 | 0.634 / 0.715 ± 0.003 | 0.224 / 0.265 ± 0.002 |
| Drosophila larva | original | binary | 50 | 0.257 / 0.025 ± 0.001 | 0.746 / 0.842 ± 0.000 | 0.286 / 0.339 ± 0.001 |
| Drosophila larva | cell class/cluster | degree | 50 | 0.786 / 0.551 ± 0.007 | 0.775 / 0.744 ± 0.014 | 0.291 / 0.287 ± 0.011 |
| Drosophila larva | cell class/cluster | strength | 50 | 0.786 / 0.553 ± 0.007 | 0.775 / 0.863 ± 0.009 | 0.291 / 0.350 ± 0.009 |
| Rat brain (areal) | original | degree | 50 | 0.426 / 0.393 ± 0.001 | 0.640 / 0.636 ± 0.002 | 0.255 / 0.246 ± 0.001 |
| Rat brain (areal) | original | strength | 50 | 0.426 / 0.394 ± 0.001 | 0.640 / 0.646 ± 0.001 | 0.255 / 0.252 ± 0.001 |
| Rat brain (areal) | original | wperm | 50 | 0.426 / 0.426 ± 0.000 | 0.640 / 0.541 ± 0.004 | 0.255 / 0.217 ± 0.002 |
| Rat brain (areal) | original | binary | 50 | 0.426 / 0.393 ± 0.001 | 0.548 / 0.550 ± 0.000 | 0.225 / 0.222 ± 0.001 |
| Macaque cortex (areal) | original | degree | 50 | 0.799 / 0.707 ± 0.013 | 0.825 / 0.498 ± 0.042 | 0.331 / 0.167 ± 0.026 |
| Macaque cortex (areal) | original | strength | 50 | 0.799 / 0.709 ± 0.014 | 0.825 / 0.734 ± 0.067 | 0.331 / 0.259 ± 0.042 |
| Macaque cortex (areal) | original | wperm | 50 | 0.799 / 0.799 ± 0.000 | 0.825 / 0.515 ± 0.055 | 0.331 / 0.170 ± 0.029 |
| Macaque cortex (areal) | original | binary | 50 | 0.799 / 0.706 ± 0.014 | 0.960 / 0.960 ± 0.001 | 0.424 / 0.427 ± 0.007 |
| Drosophila adult (FlyWire) | original | strength | 5 | 0.140 / 0.003 ± 0.000 | 0.596 / 0.716 ± 0.000 | 0.202 / 0.268 ± 0.000 |
| Drosophila adult (FlyWire) | original | binary | 5 | 0.140 / 0.003 ± 0.000 | 0.619 / 0.740 ± 0.000 | 0.214 / 0.280 ± 0.000 |
| Drosophila adult (FlyWire) | cell type (untyped kept) | degree | 10 | 0.155 / 0.009 ± 0.000 | 0.608 / 0.445 ± 0.001 | 0.207 / 0.159 ± 0.000 |
| Drosophila adult (FlyWire) | cell type (untyped kept) | strength | 10 | 0.155 / 0.010 ± 0.000 | 0.608 / 0.527 ± 0.002 | 0.207 / 0.193 ± 0.001 |
| Drosophila adult (FlyWire) | home neuropil (areal) | degree | 50 | 0.876 / 0.775 ± 0.005 | 0.861 / 0.731 ± 0.032 | 0.346 / 0.286 ± 0.013 |
| Drosophila adult (FlyWire) | home neuropil (areal) | strength | 50 | 0.876 / 0.778 ± 0.005 | 0.861 / 0.863 ± 0.018 | 0.346 / 0.347 ± 0.010 |
| Mouse V1 (MICrONS) | original | strength | 5 | 0.077 / 0.012 ± 0.000 | 0.466 / 0.460 ± 0.000 | 0.155 / 0.152 ± 0.000 |
| Mouse V1 (MICrONS) | original | binary | 5 | 0.077 / 0.011 ± 0.000 | 0.543 / 0.546 ± 0.000 | 0.187 / 0.189 ± 0.000 |
| Mouse V1 (MICrONS) | cell type | degree | 50 | 1.000 / 1.000 ± 0.000 | 0.662 / 0.662 ± 0.000 | 0.239 / 0.239 ± 0.000 |
| Mouse V1 (MICrONS) | cell type | strength | 50 | 1.000 / 1.000 ± 0.000 | 0.662 / 0.662 ± 0.000 | 0.239 / 0.239 ± 0.000 |
| Mouse V1 (MICrONS) | cell type x 100-um bin | degree | 20 | 0.883 / 0.812 ± 0.002 | 0.671 / 0.649 ± 0.003 | 0.246 / 0.235 ± 0.002 |
| Mouse V1 (MICrONS) | cell type x 100-um bin | strength | 20 | 0.883 / 0.814 ± 0.002 | 0.671 / 0.671 ± 0.001 | 0.246 / 0.247 ± 0.001 |

## Table S3. Downward share of perturbation response energy (Figure 2)

100 source nodes from the top quartile of trophic levels (8 for the 29-area macaque graph). Each null had its trophic levels recomputed and its own sources drawn from its own top quartile, so the comparison asks whether a network of the same degrees would send less of a high-level perturbation down its own hierarchy. With 3 nulls for FlyWire and MICrONS the null SD is only indicative; Figure 2 is descriptive.

| Network | Observed (mean ± SD over sources) | Null mean ± SD (across nulls) | Ratio | Nulls |
| --- | --- | --- | --- | --- |
| C. elegans hermaphrodite | 0.530 ± 0.384 | 0.769 ± 0.025 | 0.69 | 10 |
| C. elegans male | 0.478 ± 0.357 | 0.726 ± 0.018 | 0.66 | 10 |
| Platynereis larva (whole body) | 0.213 ± 0.384 | 0.652 ± 0.113 | 0.33 | 10 |
| Ciona tadpole larva | 0.573 ± 0.362 | 0.826 ± 0.039 | 0.69 | 10 |
| Drosophila larva brain | 0.467 ± 0.334 | 0.846 ± 0.023 | 0.55 | 10 |
| Drosophila adult brain (FlyWire) | 0.282 ± 0.296 | 0.794 ± 0.017 | 0.36 | 3 |
| Mouse V1 mm3 (MICrONS, proofread) | 0.741 ± 0.235 | 0.867 ± 0.008 | 0.86 | 3 |
| Rat whole brain (BAMS, areal) | 0.460 ± 0.230 | 0.453 ± 0.011 | 1.01 | 10 |
| Macaque cortex 29 areas (Markov FLNe) | 0.944 ± 0.096 | 0.752 ± 0.128 | 1.26 | 10 |

## Table S4. Exact one-sided permutation tests on the F0 ratio (degree-preserving null)

Statistic: Mann–Whitney U, the number of mammalian–non-mammalian pairs in which the mammalian ratio is larger. p is the share of all relabellings with the same group sizes whose U is at least the observed value. Species with two datasets were merged by the mean, minimum or maximum of their ratios. With complete separation p equals 1 / (number of labellings), the smallest value attainable. The all-network tests confound clade with resolution, since two of the three mammalian networks are areal.

| Unit | n | mammalian | U | U max | Labellings | p |
| --- | --- | --- | --- | --- | --- | --- |
| datasets, all | 9 | 3 | 18 | 18 | 84 | 0.012 |
| datasets, cellular only | 7 | 1 | 6 | 6 | 7 | 0.143 |
| species, all (mean) | 7 | 3 | 12 | 12 | 35 | 0.029 |
| species, cellular only (mean) | 5 | 1 | 4 | 4 | 5 | 0.2 |
| species, all (min) | 7 | 3 | 12 | 12 | 35 | 0.029 |
| species, cellular only (min) | 5 | 1 | 4 | 4 | 5 | 0.2 |
| species, all (max) | 7 | 3 | 12 | 12 | 35 | 0.029 |
| species, cellular only (max) | 5 | 1 | 4 | 4 | 5 | 0.2 |

## Table S5. Transformer and recurrent-control graphs

Largest SCC: fraction of nodes in the largest strongly connected component. A single autoregressive (AR) edge from unembedding to embedding puts every component on one directed cycle (SCC = 1) although reciprocity stays near zero, so reciprocity alone does not detect this loop. Reciprocity and SCC do not depend on the AR edge weight by definition; F0 and backward share do.

| Graph | Construction | Nodes | Edges | Reciprocity | Largest SCC | F0 | Backward share |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GPT-2 small (single pass) | AR unit weight | 158 | 11611 | 0.0000 | 0.006 | 0.287 | 0.0000 |
| GPT-2 small (with autoregressive loop) | AR unit weight | 158 | 11612 | 0.0002 | 1.000 | 0.288 | 0.0002 |
| GPT-2 medium (single pass) | AR unit weight | 410 | 80965 | 0.0000 | 0.002 | 0.309 | 0.0000 |
| GPT-2 medium (with autoregressive loop) | AR unit weight | 410 | 80966 | 0.0000 | 1.000 | 0.309 | 0.0000 |
| Pythia-1B (single pass) | AR unit weight | 146 | 10137 | 0.0000 | 0.007 | 0.301 | 0.0000 |
| Pythia-1B (with autoregressive loop) | AR unit weight | 146 | 10138 | 0.0002 | 1.000 | 0.302 | 0.0002 |
| Llama-2-70B-like (single pass) | AR unit weight | 5202 | 13366521 | 0.0000 | 0.000 | 0.325 | 0.0000 |
| Llama-2-70B-like (with autoregressive loop) | AR unit weight | 5202 | 13366522 | 0.0000 | 1.000 | 0.325 | 0.0000 |
| GPT-2 small component graph, single pass | – | 158 | 11611 | 0.0000 | 0.006 | 0.287 | 0.0000 |
| GPT-2 small component graph + AR edge | AR unit weight (1) | 158 | 11612 | 0.0002 | 1.000 | 0.288 | 0.0002 |
| GPT-2 small component graph + AR edge | AR weight = out-degree of embedding node (157) | 158 | 11612 | 0.0002 | 1.000 | 0.323 | 0.0267 |
| GPT-2 small component graph + AR edge | AR weight = mean outflow of one layer (893) | 158 | 11612 | 0.0002 | 1.000 | 0.318 | 0.0168 |
| GPT-2 small component graph + AR edge | AR weight = 10% of all residual weight (1161) | 158 | 11612 | 0.0002 | 1.000 | 0.313 | 0.0164 |
| GPT-2 small layer graph, single pass | – | 14 | 91 | 0.0000 | 0.071 | 0.286 | 0.0000 |
| GPT-2 small layer graph + AR edge | AR unit weight | 14 | 92 | 0.0217 | 1.000 | 0.36 | 0.0326 |
| GPT-2 small layer graph + AR edge | AR weight = out-degree of embedding | 14 | 92 | 0.0217 | 1.000 | 0.607 | 0.2500 |
| Looped transformer (layers 4-8 iterated), component graph | – | 158 | 11780 | 0.0287 | 0.411 | 0.317 | 0.0164 |
| Looped transformer (layers 4-8 iterated), layer graph | – | 14 | 92 | 0.0217 | 0.357 | 0.306 | 0.0109 |
| Hierarchical RNN with top-down feedback, layer graph | – | 14 | 102 | 0.2157 | 0.857 | 0.394 | 0.1078 |

## Table S6. Continuous-feedback positive control (Pythia-160M, teacher forcing; Figure 4)

Downward change: mean relative change ‖Δh‖/‖h‖ of the residual stream entering blocks 0 to l at positions after the perturbation. Computation in 32-bit floating point; a value counts as zero only if it is exactly zero. The smallest non-zero value (7.7 × 10⁻⁴) is more than 6,000 times float32 machine epsilon (1.2 × 10⁻⁷). Per-trial values are in results/rev_llm_feedback.csv.

| Feedback | λ | Trials | Non-zero | Mean ± SD | Min–max | Trials with no predicted-token change | Mean in those trials | Upward change, mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Hidden state | 0.1 | 48 | 48 | 0.0022 ± 0.0013 | 0.0008–0.0066 | 9 | 0.0014 | 0.0331 |
| Hidden state | 0.3 | 48 | 48 | 0.0043 ± 0.0023 | 0.0014–0.0106 | 16 | 0.0023 | 0.0336 |
| None (standard) | 0.0 | 48 | 0 | 0.0000 ± 0.0000 | 0.0000–0.0000 | 10 | 0.0000 | 0.0314 |
| Soft token | 0.1 | 48 | 48 | 0.0053 ± 0.0028 | 0.0018–0.0124 | 10 | 0.0027 | 0.0331 |
| Soft token | 0.3 | 48 | 48 | 0.0174 ± 0.0103 | 0.0053–0.0390 | 10 | 0.0083 | 0.0373 |

## Figure S1. Convergence of the constrained nulls

![Figure S1](../figures/figS1_null_convergence.png)

Null F0 divided by observed F0 against the number of attempted swaps per edge (log scale). (a) Cellular networks: null F0 reaches a plateau within one to two swaps per edge under both nulls, well below the 10 (3 for FlyWire and MICrONS) used in the main analyses. (b) Dense areal-scale graphs: under the degree-preserving null, null F0 keeps falling for the fly home-neuropil and MICrONS bin graphs up to 200 swaps per edge, so their observed/null ratios in Table 3 are conservative; the strength-preserving null barely moves these graphs from the observed one.
