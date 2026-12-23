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

## Sources (set by the principal, 2026-12-23)
- **Prioritize industry and academic research**: peer-reviewed papers,
  national-laboratory and agency research, utility, consultancy, and
  industry-body studies (for example Brattle, RMI, E3, EPRI, ACEEE, SEPA,
  RAP).
- **Also use** conference proceedings (for example ACEEE Summer Study,
  IBPSA Building Simulation and SimBuild, ASHRAE, IEEE PES, CIRED),
  practitioner blogs, and independent analysis. These often hold the
  practical lessons that formal reports leave out.
- **Government resources and GitHub repositories are included**: federal,
  state, and city agency publications, data portals, and regulatory
  filings; and repositories' code, READMEs, documentation, issues, and
  discussions (issues often show what breaks in practice).
- **Non-profit organizations are included**, named by the principal:
  building-electrification groups (for example the Building
  Electrification Institute and the Building Decarbonization Coalition),
  the Urban Sustainability Directors Network (USDN), and Architecture 2030.
  Look also at similar bodies (for example Institute for Market
  Transformation, New Buildings Institute, RMI, ACEEE, C40).
- **YouTube and other videos are accepted** (for example tool tutorials,
  webinars, conference talks, commission hearings). Cite the title,
  channel, date, URL, and the timestamp of the point relied on. If you
  could not open the video or its transcript, say so and treat what you
  know of it as a lead, not as evidence.
- In the Sources table, add the source type (peer-reviewed, laboratory or
  agency, government, industry, conference, blog, independent analysis,
  GitHub repository, video, tool documentation, regulatory filing). Weigh a claim by its source: a blog or
  vendor claim that decides an answer needs a second source or a label
  saying it is uncorroborated.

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
