# AI Incident Triage

Data preparation and feature engineering experiments for incident triage. The work covers label mapping, class counts, and per-incident telemetry summaries. Classifier training and live alert handling are outside the current scope.

## What this includes

| Script | Purpose |
| --- | --- |
| `explore_rcaeval.py` | Map fault codes into resource saturation or downstream service issue labels and count the cases in each category. Unknown codes remain unmapped. |
| `cpu_feature_experiment.py` | Aggregate average and peak CPU and latency, plus a count of high-CPU intervals. |
| `generate_synthetic_data.py` | Generate two seeded, fictional CPU traces for experimenting with features. |

The original exploration used a local metadata export of 735 benchmark cases. The repository runs with synthetic examples and accepts a local Parquet metadata file for the label-mapping step. [RCAEval benchmark](https://github.com/phamquiluan/RCAEval)

## Run the demos

```bash
python -m pip install -r requirements.txt
python explore_rcaeval.py
python cpu_feature_experiment.py
python generate_synthetic_data.py
```

To evaluate your own metadata export, use a local Parquet file with a `fault` column.

```bash
python explore_rcaeval.py --input data/cases.parquet
```

The CPU threshold in the feature experiment is a demonstration parameter. The examples use fictional incident IDs and measurements.
