# CS877 Deliverable 3: report data and regeneration

Student: Abdullah Jhatial (32404)
Repository: https://github.com/msee26seecs04/YOLO11-AU-IR

The PDF in this folder is the final journal-style coursework report. The separate manuscript plan is also included. The data files below are transcriptions of the student's Colab evaluation logs (percentage units), historical reproduction records, and published comparison values. They are not original full-precision Colab exports or per-epoch training histories. Original MT-ATFL and FA-DML training records supplied from Colab are included under [`../original_results/`](../original_results/); see below for their contents. Historical reproduction seed numbers are nominal and not independently verified. Missing mask data are blank, not zero. The experiments use the validation split (60 images); no held-out test results are asserted. Sample standard deviation (ddof=1) is used. Small differences of 0.01 percentage point from original logs can result from rounding. Class-specific numbers were printed to three decimal places before conversion to percentages.

## Source files

- seed_metrics.csv: individual overall Box/Mask precision, recall, AP50 and AP50-95 by method and seed (9 rows).
- class_metrics.csv: per-class Box and Mask AP50-95 for Large, Normal, Tiny UAVs, three seeds per novelty (18 rows).
- runtime.csv: fused parameters, GFLOPs, preprocessing/inference/postprocessing ms per image and reported FPS (6 rows).
- published.csv: published same-benchmark comparators from Chen et al., PLOS ONE (2025), Table 5, DOI 10.1371/journal.pone.0330074. Published AP type is not explicit. Published FPS SD for YOLO11-AU-IR (0.74) is recorded in the script; GPU RTX 3090. No published inference-only latency is entered.

## Regenerate every table and figure

From this directory:

```bash
python -m pip install -r requirements.txt
python regenerate.py
```

| Report item | Output under generated/ | Input |
| --- | --- | --- |
| Table 1 - Individual validation results | table1_seeds.csv | seed_metrics.csv |
| Table 2 - Mean and sample SD | table2_summary.csv | seed_metrics.csv |
| Table 3 - Published comparisons | table3_published.csv | published.csv |
| Table 4 - Complexity and validation speed | table4_cost.csv | runtime.csv, published.csv and the cited published FPS SD |
| Table 5 - Per-class mean and SD | table5_subgroups.csv | class_metrics.csv |
| Fig 1 - Validation AP with SD error bars | fig1_accuracy.png | seed_metrics.csv |
| Fig 2 - UAV class AP50-95 with SD error bars | fig2_subgroups.png | class_metrics.csv |

Tables are exported in machine-readable form; PDF tables use the same values with rounded formatting and different row/column arrangement where appropriate. Figures use percentage axes. Do not substitute missing values or claim statistical significance.

## Experiment provenance

| Method | Code revision | Run folders for actual seeds 1, 2, 3 |
| --- | --- | --- |
| MT-ATFL | atfl-novelty / 27969cba203ae1668fd68f90429ff20f53fe1d66 | MT_ATFL_seed12, MT_ATFL_seed2, MT_ATFL_seed3 |
| FA-DML | main / 62876e1b31f1044add03fdb0598dfbca164dbd89 | FA_DML_seed13, FA_DML_seed2, FA_DML_seed3 |
| Previous reproduction | not verified | nominal seeds only; no paired causal inference |

Both novelties: 100 epochs, batch 16, imgsz 640, SGD, workers 2, deterministic=True, close_mosaic=0, explicit seeds 1-3. Best checkpoints evaluated on validation. Failed/incomplete runs excluded. Dataset source MyDrive/Data_ai_1/AUVD. No measured ATFL weight-change stability endpoint is available; threshold logging alone does not prove stability. Historical baseline mask results and controlled baseline seed verification remain missing.

## Original training records

The supplied Colab archive is extracted under `original_results/` at the repository root. It contains `args.yaml`, per-epoch `results.csv`, and `results.png` for all three MT-ATFL runs (`MT_ATFL_seed12`, `MT_ATFL_seed2`, `MT_ATFL_seed3`) and all three FA-DML runs (`FA_DML_seed13`, `FA_DML_seed2`, `FA_DML_seed3`), plus `MT_ATFL_final_results_20261225_113658.csv`. The run-folder names are preserved exactly as supplied; the provenance table above records the actual seed mapping. The archive is attached to the [d3-final release](https://github.com/msee26seecs04/YOLO11-AU-IR/releases/tag/d3-final). No model weights are included and no models were retrained.

## Export original evidence (Colab)

The original records from this submission are already included above. For a future export, mount Drive and upload export_originals.py to /content, then run:

```python
from google.colab import drive
drive.mount('/content/drive')
%run /content/export_originals.py
```

Download the resulting d3_originals_* folder (zip it first if needed) from Data_ai_1 in Drive, review for private data, and add it under original_results/ in the repository. This export does not modify training runs. Review that both final evaluation CSVs are included; the exporter uses filename patterns, so check for differently named files. No model retraining is required for packaging. The export includes checkpoint hashes, not model weights. Add the historical baseline's original records if available.
