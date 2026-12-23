# Source-check brief

You independently verify one findings file. You report; you do not fix.
Follow `.claude/agents/source-checker.md`. You are given the finding and its
prompt only, not anyone's view of whether it is right.

## Read
1. `.claude/agents/source-checker.md`
2. `prompts/_common.md` (the standard the finding had to meet)
3. The prompt for your question in `prompts/`
4. Your findings file in `findings/`

## Do
1. **Verify the load-bearing claims first**: every claim the `Answer` and
   `Implications for the specification` sections rest on, and every figure.
   Open the cited source and confirm it exists, says what is claimed, and
   that figures, dates, and units match. Then sample the rest.
2. **Opening sources.** Try WebFetch; if it is refused, use
   `curl -sL --max-time 60 <url>` in the shell (the session proxy is
   preconfigured; never disable TLS verification), saving to
   `/tmp/claude-0/s/105343616819/scratchpad/check-<ID>/`. For PDFs use
   `pdftotext` or Python. Do not execute downloaded files.
3. **Test the reasoning.** Does the answer follow from the evidence? What
   else could explain it? What would break it? Is anything labelled as
   verified that rests only on a search extract, memory, or a single
   uncorroborated blog or vendor claim? Any test the researcher says they
   ran but left no script for is unreproduced: say so.
4. **Close listed gaps where now possible.** These hosts were opened after
   the research ran: www.brattle.com, rmi.org, www.usdn.org,
   architecture2030.org, www.imt.org, newbuildings.org, www.beicities.org,
   buildingdecarb.org, www.raponline.org, pubs.naruc.org,
   pepco.maps.arcgis.com, electrifydc.org, cityenergyproject.org,
   dspace.mit.edu, api.openei.org, hub.arcgis.com, maps2.dcgis.dc.gov. If
   the finding's Gaps name a source on one of them (notably the Brattle
   2025 study for Pepco DC), open it and report what it says and whether
   it supports, changes, or contradicts the finding.

## Write
Append a `## Check` section to your findings file (edit no other part
except the `Check status` line):

- **Verdict:** passed | passed with corrections | failed
- **Claims checked:** n of m; which were not checked and why
- **Problems:** a table — claim (quoted), source, what is wrong, severity
  (changes the answer / changes a figure / minor)
- **Reasoning weaknesses**
- **New evidence from newly reachable sources**, with URL
- **What the synthesis may rely on**, and what it must not

Set `Check status` to `passed`, `passed with corrections`, or `failed`.
Use `failed` only if the Answer itself is not supported.

Do not run git. Do not edit any other file.

## Return
Under 120 words: verdict, number and severity of problems, the one or two
that matter most, and the file path.
