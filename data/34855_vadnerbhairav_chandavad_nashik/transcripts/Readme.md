# AI Usage Transcripts

## Overview

AI tools were used throughout this project as a development partner for problem understanding, experimentation, debugging, and implementation.

The objective was not to have AI solve the task directly, but to accelerate exploration of geospatial processing techniques, boundary alignment strategies, and evaluation methods.

The final solution design, experimentation choices, debugging process, and submission decisions were made through iterative testing against the provided village data and self-scoring tools.

---

## ChatGPT Usage

ChatGPT was used for:

### 1. Understanding the Problem

Initial discussions focused on:

* Understanding the BhuMe challenge requirements.
* Understanding the relationship between:

  * input.geojson
  * imagery.tif
  * boundaries.tif
  * example_truths.geojson
* Understanding the evaluation metric (IoU).
* Understanding the expected prediction format.

Topics discussed:

* Polygon alignment.
* Geospatial coordinate systems.
* Confidence calibration.
* Evaluation methodology.

---

### 2. Dataset Exploration

ChatGPT assisted with:

* Inspecting CRS information.
* Understanding raster dimensions.
* Understanding plot geometries.
* Checking alignment between imagery and boundary rasters.

Example investigations:

* Raster size inspection.
* CRS validation.
* Boundary visualization.
* Example truth analysis.

---

### 3. Boundary-Based Alignment Strategy

Multiple approaches were considered:

#### Approach A — Global Shift

Compute a single village-wide shift using sample plots.

Pros:

* Simple.
* Fast.

Cons:

* Local errors remain.

#### Approach B — Local Boundary Alignment

For each plot:

1. Extract nearby boundary evidence.
2. Generate candidate shifts.
3. Score shifts against boundary pixels.
4. Select the best alignment.

This became the primary solution.

---

### 4. Confidence Scoring

Several confidence formulations were explored.

Final confidence was based on:

* Relative strength of the best alignment score.
* Separation between the best candidate and alternative candidates.
* Boundary agreement quality.

Low-confidence plots were marked as:

```text
flagged
```

instead of forcing corrections.

This was done to improve reliability and reduce false corrections.

---

### 5. Evaluation

ChatGPT assisted with:

* Creating inspection scripts.
* Visualizing predictions.
* Comparing predictions against example truths.
* Computing IoU statistics.
* Investigating centroid error.

Observed public evaluation:

* Median IoU: 0.887
* Improvement over baseline: +0.303
* Accurate @ IoU ≥ 0.5: 100%

---

### 6. Debugging

Several issues were investigated:

#### Missing Plot 1763

The public scorer raised:

KeyError: 1763

Investigation showed:

* Plot 1763 exists in example_truths.geojson.
* Plot 1763 does not exist in input.geojson.

This appears to be a dataset inconsistency rather than a prediction-generation issue.

The browser-based evaluator successfully scored the submission despite this discrepancy.

---

### 7. Code Development

ChatGPT assisted in:

* Script generation.
* GeoPandas workflows.
* Raster processing.
* Boundary extraction.
* Candidate-shift evaluation.
* Visualization tools.
* Validation scripts.

Examples include:

* boundary_shift.py
* score_shift.py
* evaluate_boundaries.py
* generate_predictionsv2.py
* inspection utilities

---

## Lessons Learned

Key observations:

1. Public cadastral boundaries often exhibit systematic offsets.
2. Local alignment outperforms a single global shift.
3. Confidence estimation is as important as correction quality.
4. Visual inspection remains valuable even when quantitative metrics are available.
5. Robust geospatial workflows require careful handling of CRS transformations and geometry validity.

---

## AI Conversation Links

Add exported ChatGPT conversation links below:

* Conversation 1:
* Conversation 2:
* Conversation 3:
* Conversation 4:
* Conversation 5:

(Replace with actual shared links.)

---

## Declaration

AI tools were used as development and reasoning assistants throughout the project. Final implementation choices, experimentation, debugging, and submission decisions were made through iterative testing on the provided datasets.
