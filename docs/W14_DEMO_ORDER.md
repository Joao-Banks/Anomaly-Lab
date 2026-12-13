# W14: Show every SRS requirement in your 15-minute MP4

Record the *real* application in your Windows browser and briefly show the Python source in VS Code. Do not substitute a mockup for execution.

1. **Open VS Code (M06–M07).** Point out `anomaly_core.py` and the two scikit-learn models; run `python -m pytest -q` and `python verify_project.py`.
2. **Launch Streamlit.** Run `python -m streamlit run app.py` using `.venv` and open `localhost:8501`.
3. **M01–M04.** Upload `data/demo_228.csv`; show its 228×4 size, 10-row preview and numeric-only feature selector (`Segment` excluded).
4. **M06–M10.** Click Run Analysis with Feature 1 + Feature 2 and 5% sensitivity. Show both counts (12 and 12), 99.1% *agreement* (not accuracy), plot views, labels and independent scores in all 228 result rows.
5. **S01.** Toggle anomaly-only records on then off; switch selected plot model.
6. **M11 and S04.** Download the annotated dataset and two-row comparison summary; open both CSVs and verify counts.
7. **S02.** Set sensitivity to 10% and click Run Analysis again; demonstrate new results for both detectors.
8. **S03.** Select Feature 3 along with Feature 1 and Feature 2, click Run Analysis, and select Feature 3 as the plot X axis.
9. **M05.** Upload `data/missing_values_30.csv`, run using two features and show missing-value fill counts: 3 in Feature 1, 2 in Feature 2; confirm plotted points remain present.
10. **M02.** Upload `invalid_24_rows.csv` and `invalid_text_only_30.csv`, optionally `invalid_2001_rows.csv`; show actionable rejections.
11. **Close with limitations.** Local CSV analyses; no accounts, cloud or guaranteed ground-truth accuracy. Share technical lessons and next steps.

**Recording tip:** Pre-practice the demo once so you can navigate the controls quickly. Insert the captured IDE/browser segment into your PowerPoint, read your remaining slide script, export to MP4, and watch the exported MP4 all the way through.
