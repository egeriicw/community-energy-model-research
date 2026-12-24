# Pepco DC public data survey: common brief (series D)

**Approved by the principal 2026-12-24** ("search the annual report, all
filings in the last 2–3 years, and the MEDSIS back files; they provide a lot
of data, not aggregated in one place; make it make sense by going deep").

## The hypothesis to test
Pepco and the DC Public Service Commission already publish most of the data a
community energy model needs for Washington, DC, but scattered across
dockets, annual reports, compliance filings, maps and web pages, in PDFs and
spreadsheets that were never meant to be combined. If catalogued precisely
and joined on common keys, they would replace much of what the team thought
it had to ask Pepco for.

## What the team already knows (do not repeat; build on it)
`findings/Q3.md`, `Q5.md`, `Q5a-pepco-hourly-class-load.md`, `Q9.md`,
`Q10.md`, and `synthesis/check-residential-gap.md`, each with its `## Check`.
The outstanding data requests are in `synthesis/recommendation.md`
("Data requests, ranked"): feeder and substation hourly load, ratings,
customers by feeder and class, building-to-feeder links, feeder-to-substation
links, bill-frequency tables, apartment rate-schedule split, vacant accounts,
solar by feeder, losses.

## Your job
Survey your lane (given in your prompt) exhaustively and **go into the
documents**: open the filings, find the tables, and record exactly what each
one holds. A list of document titles is not enough.

For every dataset or table you find, record one row:
- **ID** (your lane letter + number), **title**, **docket / report / page**,
  **filing date**, **direct URL** (exactly as fetched), **file type and size**
- **what it measures** (plain words) and **units**
- **granularity**: geography (system, DC, ward, zip, neighborhood, substation,
  feeder, building, customer class, rate schedule), time (hourly, monthly,
  annual; which years), and the number of rows
- **keys present** (feeder number, substation name, ward, zip, rate schedule
  code, account class, premise type, building ID, date): spelled exactly as
  in the source, with two or three example values
- **how often it is filed** and where earlier years are
- **public or redacted** (say what is redacted)
- **what model need it serves** (use the list above) and **what it can be
  joined to**, by which key
- **quality notes** (scanned image, inconsistent names, totals that do not
  add up)

## Extract, do not just describe
For the five to ten most valuable tables in your lane, extract the data into
tidy CSV files (one row per observation, plain column names, a `source_id`
column) with a short data dictionary. These are public regulatory filings, so
extracted tables may go in the repository under `data/pepco-public/<lane>/`
(keep each file under 5 MB; never commit the source PDFs or spreadsheets
themselves, and never commit raw data from `supplierrt.pepcoholdings.com`,
whose reuse terms are unread). Keep downloads in
`/tmp/claude-0/s/105343616819/scratchpad/data-<lane>/raw/` and scripts in
`…/data-<lane>/code/`; copy scripts to `analysis/D-<lane>/`. Run Python with
`python3 -I`. Check every extracted table against a total printed in the
source and report the match.

## Access
Reachable: `edocket.dcpsc.org`, `dcpsc.org`, `www.dcpsc.org`,
`www.pepco.com`, `supplierrt.pepcoholdings.com`, `pepco.maps.arcgis.com`,
`hub.arcgis.com`, `maps2.dcgis.dc.gov`, `opendata.dc.gov`, `doee.dc.gov`,
`www.pjm.com`, `www.eia.gov`, `www.brattle.com`. Use WebFetch; where a host
refuses it, `curl -sL --max-time 120` through the session proxy (never
disable TLS verification). The e-docket is a web application: work out how
its search and document links behave (form posts, query parameters, document
IDs) and write the working recipe down so others can reuse it. Public pages
only; no logins. Record every blocked host and URL exactly.

## Write
`findings/D<lane>-<slug>.md`: status line (unchecked); the answer to the
hypothesis for your lane in five lines; the access recipe; the catalogue
table (every dataset, all fields above); the extracted tables and what they
show (headline numbers, with page references); **surprises** (data the team
believed was not public); joins you tested and whether the keys actually
match; what is still missing; log of attempts; sources. No word limit on the
catalogue; keep prose plain and short. Do not run git. Do not edit existing
files.

## Time
You have about 35 minutes. Breadth first (find everything), then depth on the
most valuable tables. If you run short, say what you did not reach.
