# Comparing pixel and segment clustering in multispectral imagery

Two ISO Cluster runs each returned ten groups. After weighting for group size, the pixel run had 7.93 effective groups and the segment run had 9.11.

![Comparing pixel and segment clustering in multispectral imagery results](results.svg)

## Measuring balance

A cluster containing most observations can hide how little the remaining clusters contribute. For each run, divide each cluster count by the total, square the resulting shares and take the reciprocal of their sum. Ten equally sized groups score ten. Less balanced runs score lower.

| Unit | Observations per run | Returned groups | Effective groups |
|---|---:|---|---|
| Pixels | 126,557 | 6 / 8 / 10 | 5.79 / 6.98 / 7.93 |
| Segments | 277 | 2 / 6 / 10 | 1.94 / 5.75 / 9.11 |

Each segment counts once regardless of area. Pixel and segment runs also use different feature sets. The results describe membership balance within each run. They cannot establish which method maps land cover more accurately.

## Data and reproducibility

The CSV records cluster sizes from six ArcGIS Pro ISO Cluster model definitions for four-band imagery. All runs allowed up to ten groups. Pixel runs used four bands. Segment runs incorporated segment color and band means. Cluster IDs have meaning only within a run.

Run `python analyze.py` with Python 3.10 or newer. The script reads [clusters.csv](clusters.csv), prints the statistics and regenerates the chart. The repository contains derived measurements. Original imagery is excluded.
