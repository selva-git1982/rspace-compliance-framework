R-SPACE | ICAIC 2027 reproducibility supplement
Use Python 3.12 with its standard sqlite3 module. No third-party packages.
Run these commands from the unzipped directory (Git required for checkout).

git clone https://github.com/selva-git1982/rspace-compliance-framework.git engine
git -C engine checkout --detach 5f4d80117d3d1b0ebc28a5f0739823086d218fcf
python run.py engine

Alternatively pass the path to an existing checkout at that revision.
Run without Python optimization so assertions remain active.
The runner executes the 27 original tests, RSPACE_check.py (SQL comparison,
unchanged and altered evidence, Table I and Fig. 2 means), then coverage.py
(128 subsets). coverage.csv is overwritten. Save a copy before rerunning.
expected.txt is the captured standard output. Python build and SQLite versions
may differ. The unit test summary appears separately on standard error.

coverage.csv has one row per subset. Empty retained means no checks.
extra_releases counts decisions beyond the single valid release among 1458
cases. missed_fault_types counts releases among the ten injected faults.
missed_witnesses counts releases among the seven isolated failures.
Inputs are synthetic. The SQL predicate shares the policy specification.
This supplement is separate from the cited engine revision.
