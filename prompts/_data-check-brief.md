# Data survey check brief (series D)

You independently check one lane of the Pepco DC public data survey. You
report; you do not fix. Do not run git. Edit only your lane's findings file,
by appending a `## Check` section in the format of `prompts/_check-brief.md`
(read it, and `prompts/_data-common.md`, first).

## What to test
1. **Does each catalogued dataset exist as described?** Open the source for
   every dataset the findings calls high-value, and a sample of at least a
   third of the rest. Confirm docket, date, page, granularity, keys, years,
   and public/confidential status. Report every mismatch.
2. **Are the extracted tables right?** For every CSV in your lane's
   `data/pepco-public/<lane>/` folder: re-open the source, pick at least 20
   values spread across the table (first, last, and random rows; more for
   hand-typed or scanned tables) and compare. Recompute any total the
   findings says matches a printed total. Report the error rate per table and
   name any table that should not be used.
3. **Are inferences sound?** Each inferred or calculated quantity (for
   example customers per feeder from outage reports, feeder locations decoded
   from equipment codes, peak load from rating minus spare capacity, DC's
   share of the Pepco zone, the meaning of segment codes) must be re-derived
   your own way, or tested against an independent source. Say whether it
   holds, with numbers, and what error to attach.
4. **Do the join keys work?** Test each join the findings claims, on the
   actual files: match rate, duplicates, format traps (leading zeros,
   renamed substations, retired feeders).
5. **"Not public" claims.** For each thing the findings says is not public,
   spend ten minutes trying to prove it wrong.
6. **Publication care.** Flag any extracted table that contains personal
   data (names, home addresses, account numbers), anything stamped
   confidential, or data from a source whose reuse terms are unread
   (`supplierrt.pepcoholdings.com`, Pepco map and outage-map services).

Scratch: `/tmp/claude-0/s/105343616819/scratchpad/check-D<lane>/`; scripts
to `analysis/D-<lane>-check/`; `python3 -I`. Access notes are in
`prompts/_data-common.md` and your lane's findings file. You have about 45
minutes; say what you did not reach.

## Return (under 130 words)
Verdict (passed / passed with corrections / failed); tables checked and any
not to be used; which inferences hold and which do not; join results;
anything found public that the findings said was not; file path.
