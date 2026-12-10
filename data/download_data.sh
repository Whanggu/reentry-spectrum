#!/usr/bin/env bash
# Downloads all connectomes used in the paper from the Netzschleuder repository (https://networks.skewed.de).
# Total download about 700 MB (FlyWire ~150 MB zipped, MICrONS ~70 MB zipped). Run from the repository root.
set -euo pipefail
cd "$(dirname "$0")"
get () {  # get <local folder> <netzschleuder dataset> <network name>
  mkdir -p "$1"; curl -sSL --fail -o tmp.zip "https://networks.skewed.de/net/$2/files/$3.csv.zip"
  unzip -o -q tmp.zip -d "$1"; rm tmp.zip; echo "ok $1"
}
get hermaphrodite_chemical_corrected celegans_2019 hermaphrodite_chemical_corrected
get male_chemical_corrected          celegans_2019 male_chemical_corrected
get hermaphrodite_chemical_synapse   celegans_2019 hermaphrodite_chemical_synapse
get fly_larva                        fly_larva     fly_larva
get cintestinalis/cintestinalis      cintestinalis cintestinalis
get platynereis_connectome/platynereis_connectome platynereis_connectome platynereis_connectome
get rat_brain_bams/2013              rat_brain_bams 2013
get macaque_markov/flne              macaque_markov flne
get flywire/min5                     flywire       min5
get microns_mm3/v1412                microns_mm3   v1412
