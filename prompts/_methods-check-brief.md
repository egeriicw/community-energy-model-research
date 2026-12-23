# Methodology check brief

You independently check one methodology study in `methods/`. You report;
you do not fix. Follow `prompts/_check-brief.md` in full (how to open
sources, what to write, the Check section format, the return format),
reading "findings file" as your `methods/` file, and with these additions.

## Read
`prompts/_check-brief.md`, `prompts/_common.md`,
`prompts/_methods-common.md`, your prompt in `prompts/`, your study in
`methods/`.

## Additional tests
1. **Is the method explained correctly?** Check each step, equation, and
   definition against the method's own documentation. A principal will
   learn the method from this text: flag anything wrong, misleading, or
   stated more firmly than the source supports.
2. **Redo the worked example's arithmetic** by hand or in Python. Report
   any number that does not reproduce.
3. **The study's own calculations on real data** (if any) are unverified
   until you rerun them. Scripts, where kept, are in `analysis/<ID>-tests/`
   (M1, M5, M7 only). Rerun what you can; where there is no script or you
   cannot rerun, say the figure is unreproduced.
4. **Illustrative versus evidenced.** Flag any illustrative number that the
   text or its "What this means for our model" section treats as evidence.
5. **Does it meet the six-part standard** in `prompts/_methods-common.md`
   (purpose; steps with operations; worked example; where error enters with
   evidence; what it cannot do; what it takes)? Name what is missing.
6. **Newly useful sources.** If a named source the study could not open is
   reachable now, open it and report what it adds or changes.
