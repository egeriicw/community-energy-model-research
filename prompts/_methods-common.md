# Methodology series — common brief

Applies to prompts M1–M11. Read `prompts/_common.md` first (scope,
constraints, sources, standard); this file adds to it and wins where they
differ.

## Purpose
The principal wants to **understand the methodologies**: how each one
actually works, not only which to choose. Write to teach an experienced
energy consultant who has not built one of these models.

## What "explain the method" means
For every method or case you cover:

1. **What it is for** and the question it answers.
2. **The steps, in order.** For each step: what goes in, what is done to it
   (the actual operation — the equation, the sampling rule, the regression,
   the scaling — in plain words, with the formula where there is one), what
   comes out, and what choice the modeller makes there.
3. **A small worked example** with numbers, real where a source gives them,
   otherwise labelled illustrative.
4. **Where error enters** at each step, how large published evidence says
   it is, and how practitioners check for it.
5. **What it cannot do**, and the common ways it is misused.
6. **What it takes**: data, tools, skill, time.

Define each technical term once, where first used. Prefer a numbered
procedure and a table to long prose.

## Evidence
- The earlier findings `findings/Q1.md`–`Q13.md` are background. Each ends
  with a `## Check` section that overrides its body. Cite them by ID; do
  not repeat them; go deeper than they did.
- Read method documentation and method sections of the studies themselves.
  A method described only from an abstract or a search extract is a lead,
  not an explanation: say so.
- If WebFetch is refused, use `curl -sL --max-time 60 <url>` in the shell
  (proxy preconfigured; never disable TLS verification), saving under
  `/tmp/claude-0/s/105343616819/scratchpad/<your ID>/`. Use `pdftotext` or
  Python for PDFs. Do not execute downloaded files.

## Output
- Write to `methods/<ID>-<slug>.md` (path given in your prompt). Use the
  headings of `findings/_template.md`, replacing `## Evidence` with
  `## The method, step by step` (or one such section per method or case),
  and keeping `## Sources` with the source-type column.
- Length: 2,000–3,500 words plus tables.
- End with **What this means for our model**: the method choices it points
  to, each marked supported, judgment, or open.
- Do not run git. Edit no file but your own output.

## Return
Under 150 words: the method in three or four lines, the main source of
error, confidence, gaps, file path.
