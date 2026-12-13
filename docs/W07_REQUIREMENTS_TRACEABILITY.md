# W07 requirements traceability matrix

**Baseline:** `CSE499_W07_Requirements_Specification_Joao_Banks.pdf` (uploaded SRS, Week 7).  
**Evidence convention:** **Automated = verified** means a local core/Plotly test passed; **UI = manual verification pending** means the Streamlit screen still needs to be checked on the Windows machine. All screen-based acceptance is pending until confirmed by the student.

| ID | SRS feature | Implemented in | Automated evidence | Windows UI demonstration to record |
|---|---|---|---|---|
| M01 | CSV import | `app.py` uploader; `read_csv_bytes` | `test_m01_accepted_csv_loads` | Upload `demo_228.csv`, show file name and 228 rows |
| M02 | Reject invalid CSV with reason | `read_csv_bytes` / `validate_frame` | `test_m02_invalid_fixtures_rejected`; boundary tests | Upload 24-row, 2001-row and text-only fixtures; show clear rejection |
| M03 | Preview ≤10 rows and counts | `app.py` preview | `test_m03_preview_dimensions` | Show first 10 rows, 228 rows × 4 columns |
| M04 | Select 2–10 numeric features | `app.py` selector; `prepare_features` | `test_m04_only_numerical_and_2_to_10`; 10/11 test | `Segment` unavailable; one selected feature disables Run |
| M05 | Median-impute missing numbers | `prepare_features` | `test_m05_median_impute_known_missing` | `missing_values_30.csv`, 3 and 2 missing values filled |
| M06 | Isolation Forest labels every row | `analyze` | `test_m06_m07_both_models_run_per_row_and_keep_alignment` | Show 228 IF labels |
| M07 | LOF labels same rows | `analyze` | `test_m06_m07_both_models_run_per_row_and_keep_alignment` | Show 228 LOF labels |
| M08 | Row-level labels and scores | `analyze` / `app.py` table | `test_m08_labels_and_independent_numeric_scores` | Show ID + 4 model output columns in results table |
| M09 | Model-specific scatter plot | `plots.py` / `app.py` | `test_m09_plotly_two_models_have_correct_axis_names_and_all_records` | Switch plot model; show distinct classifications and legend |
| M10 | Counts and agreement (not accuracy) | `analyze` / `app.py` metrics | `test_m10_agreement_exactly_matches_predictions` | Show 12 IF (5.3%) / 12 LOF (5.3%) / 99.1% agreement on reference dataset |
| M11 | Download annotated CSV | `results_csv` / button | `test_m11_csv_export_complete_even_when_visible_filtered` | Export/reopen CSV, show 228 rows and original columns |
| S01 | Filter anomaly-only table | `filtered_records` / checkbox | `test_s01_filter_is_reversible` | Turn flagged-only on/off and switch model |
| S02 | Sensitivity 1–10% | `analyze` + slider | `test_s02_sensitivity_changes_for_both_models` | Set 10%, rerun, compare to 5% |
| S03 | Select scatter axes | `plots.py` + selectors | `test_s03_plot_axis_choice_changes_coordinates` | Select Feature 3 as X-axis after 3-feature run |
| S04 | Export model summary | `comparison_frame` + button | `test_s04_summary_matches_screen` | Download two-row comparison CSV |

**Known scope limitation:** No ground-truth labels are used for training, so classification *agreement* cannot establish accuracy.  
**Current QA limitation:** The Streamlit web UI was not launched in the preparation environment, because that environment could not install Streamlit. The student's Windows machine is the deployment/acceptance environment and must be used for the final screen recording.

## Week 04 initial requirements cross-check

The earlier W04 document enumerated 12 initial functional requirements (FR-01–FR-12),
which were refined into the W07 baseline. The new interface also covers all of the original behaviors:

| W04 ID | Original behavior | Evidence / W07 equivalent |
|---|---|---|
| FR-01 | Upload a CSV | M01 |
| FR-02 | Validate / reject with explanation | M02 |
| FR-03 | Preview records, row/column counts, feature availability | M03 + M04 |
| FR-04 | Select numerical features | M04 |
| FR-05 | Run Isolation Forest | M06 |
| FR-06 | Run Local Outlier Factor | M07 |
| FR-07 | Display anomaly records for a chosen model | M08 + S01 |
| FR-08 | Show per-record anomaly score | M08 |
| FR-09 | Visualize normal vs anomalous | M09 |
| FR-10 | Compare both algorithms | M10 |
| FR-11 | Show flagged counts **and percentages** | M10 plus W04-FR11 percentage enhancement |
| FR-12 | Download annotated data | M11 |

The only extra W04 detail omitted from the original W07 metric wording was **flagged-row percentage**; it is now implemented in the dashboard and comparison download and covered by an automated regression test.
