# Q4 sampling test

Scripts the Q4 source-checker used to rebuild the DC ResStock sampling test
reported in `findings/Q4.md` (Check section). Kept as written by the checker;
not reviewed or rerun since. `ts.py` downloads public ResStock DC hourly
profiles; `t.py`, `u.py`, `v.py` run the sampling and matching tests.
Each takes a working data directory as its first argument.
