# Building stock workbooks: common brief (series S)

You build one Excel workbook that is a working **building stock model focused
on energy use**, for Washington, DC as the test case, from this programme's
checked research. The principal is a consultant who will open it, change
assumptions, and reuse the layout for other communities.

Repository: /home/user/community-energy-model-research (absolute paths; do not
run git; edit no existing file). Read first: CLAUDE.md; synthesis/recommendation.md;
synthesis/model-specification.md sections 2, 3, 5.1–5.4 and 8; synthesis/pepco-data-atlas.md
("answer first" and Part 3); synthesis/check-residential-gap.md. Each findings/
and methods/ file ends in a `## Check` that overrides its body. Checked public
tables are in data/pepco-public/ (READMEs in each folder).

## Rules for the workbook
1. **Live formulas.** Every calculated cell is a formula a reader can trace.
   No hard-coded results. Build with openpyxl (`python3 -I`), then recalculate
   and verify (LibreOffice headless if installed; otherwise recompute every
   formula result independently in Python and compare). Zero formula errors.
2. **Sheets, in this order:** `README` (purpose, how to use, what it can and
   cannot claim, version, date); `Inputs` (source data, each block with source
   ID, year, URL or repo path); `Assumptions` (every judgment in one place,
   each labelled J with its range; input cells shaded so the reader knows what
   to change); calculation sheets; `Calibration` (control totals, factors,
   before and after); `Checks` (reconciliations that must hold, each showing
   PASS or the gap); `Results` (the stock table and summaries); `Sources`.
3. **Every number has a provenance flag:** M measured, C calibrated, U
   unvalidated or assumed; and where the research gives one, a low and high.
4. **Units in column headers** (kWh, therms, kBtu, sq ft). Site energy unless
   stated. State the year of every figure.
5. **Use checked figures only**, citing the file. Where the research has no
   figure, fetch it from a public source on an allowed host (curl -sL
   --max-time 120 through the proxy; see prompts/_data-common.md for access
   notes), record it in `Sources`, and flag it unchecked. If a needed source
   is blocked, put a clearly marked placeholder in `Assumptions` and list it
   under "needs data" in the README: never invent a figure silently.
6. **Aggregates only.** No rows for individual buildings, accounts or
   addresses. Smallest cell: a segment (type × size or vintage band × fuel),
   and where geography is used, the ward or zip code. No segment built from
   fewer than five buildings is shown separately.
7. **Calibration target, electricity:** Pepco DC billed sales, about 10.2 TWh
   in 2025 (atlas), split by class from the checked tables; not the 9.1 TWh
   market-report figure. State the gas and district-heat control totals and
   their sources, or mark them as needing data.
8. **Generalise.** A `Community` block on `Inputs` holds everything specific
   to DC, so another community can be dropped in; say on `README` which
   public US sources fill each block elsewhere.

Scratch: /tmp/claude-0/s/105343616819/scratchpad/stock-<id>/. Builder script
to analysis/S-<id>/ (the workbook must be reproducible from it). Workbook and
a one-page method note to models/. Keep the workbook under 5 MB.

## Return (under 150 words)
What the workbook contains; headline results with flags; which checks pass
and fail; placeholders and blocked sources; file paths.
