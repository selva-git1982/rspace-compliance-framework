# R-SPACE policy coverage and release evidence

From the repository root, run `python experiments/policy_coverage/run.py .` with Python 3.12 and SQLite support. Keep assertions enabled. The runner replaces coverage.csv and recall.csv. Compare its standard output with expected.txt, allowing for local version differences. Unit test messages appear on standard error.

To reproduce separately from the extracted folder, run

    git clone https://github.com/selva-git1982/rspace-compliance-framework.git engine
    git -C engine checkout --detach 5f4d80117d3d1b0ebc28a5f0739823086d218fcf
    python run.py engine

RSPACE_check.py compares Python and SQL decisions, verifies evidence edits, checks the three blocked-run examples and reruns synthetic workloads. recall.csv covers seeds 0–9, 10,000 jobs per seed, fault probability 0.50. All nine configurations use the same records within a seed. Counts and recall are checked against results/advanced_runs.csv. To regenerate the single-omission chart, run python plot_recall.py from this folder with Matplotlib installed. Dots represent seeds and diamonds indicate arithmetic means.

coverage.py enumerates 128 subsets. In coverage.csv, retained lists active checks, extra_releases counts releases beyond the valid case, missed_fault_types counts permitted fault scenarios out of ten, and missed_witnesses counts permitted single-failure cases out of seven. This is a bounded omission model with synthetic data and a shared specification.
