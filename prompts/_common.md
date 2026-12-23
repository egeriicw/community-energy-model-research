# Common brief — read before your own prompt

Applies to every research prompt in this folder.

## Programme
We are specifying a community energy model. Read the **Scope** section of
`agenda/research-agenda.md` first: it sets purpose, scale, sectors, place,
data, tools, and builder. The constraints that most often decide an answer:

- Open-source tools only.
- No customer-level interval (AMI) data. Public data, aggregated utility
  data, and public grid data only.
- Built and run by one consultant working with AI agents; laptop for
  testing, cloud for full runs.
- Method must transfer to any US community; Washington, DC (Pepco; DC Public
  Service Commission) is the test case.
- One model must serve planning, VPP, microgrid, and bill-impact uses.

## Standard
- Follow `.claude/agents/researcher.md`.
- Write your findings to the output path in your prompt, using
  `findings/_template.md`. Do **not** edit `sources/source-log.md` (other
  agents are writing in parallel); list sources in your own findings file.
- Access date for sources: 2026-12-23.
- Check tool facts (licence, latest version, maintenance status, inputs,
  outputs) against the tool's own repository or documentation, not memory.
- If a source cannot be reached, say so in Gaps; do not cite it from memory
  as if read. Label anything from memory as "unverified recollection".
- End your findings with a section **Implications for the specification**:
  the concrete choices this answer points to, each marked as supported,
  judgment, or open.
- Length: 800–1,800 words plus tables.
