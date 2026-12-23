# M3b — The Zero Cities webinar on building stock assessments

**Supplements:** `methods/M3a-zero-cities-stock-method.md`
**Date:** 2026-12-23
**Check status:** unchecked

## Answer

**The webinar has not been watched.** Google Drive now opens, but Session 3 is a video, and Drive serves the video from another host, `drive.usercontent.google.com`, which is blocked. No slides, transcript, description, or spreadsheet is linked beside it.

One thing did open: Drive's preview picture, a single frame of the recording. It shows the Minneapolis Excel workbook on screen, with its sheet tabs and scenario results readable. That frame is the only evidence here about the tool's contents. It confirms that the spreadsheet exists, shows how it is laid out, and shows how policy scenarios are reported. It does not show formulas, energy-use assumptions, or any check against utility totals.

## Confidence

- **High** that the recording exists, is public, and shows this workbook.
- **Medium** on figures read from the frame: the text is small, and one label is hidden.
- **Low** on how the scenarios are calculated: inferred from one frame of a draft file.

## What opened

All four recordings linked from the USDN page [S1] have public Drive pages. None could be played or downloaded.

| Session | File title | Type | Size (MB) | Read |
|---|---|---|---|---|
| 1 | 11-2-20 Zero Cities Webinar Series - Racial Equity Assessment Tools.mp4 | Video | 562 | Page and preview frame (participants only) |
| 2 | 11.18.20 Zero Cities Webinar - Codes Engagement and Stretch Codes.mp4 | Video | 328 | Page and preview frame (a building-code slide) |
| **3** | **12.18.20 Zero Cities Webinar - Building Stock Assessments and Decarbonization Roadmaps.mp4** [S2] | Video | 353 | Page and preview frame (**the workbook**) |
| 4 | 2.12.21 Zero Cities Project Webinar - Building Relationships Between Cities and Community-Based Organizations.mp4 | Video | 448 | Page and preview frame (participants only) |

Dates come from the file titles. The pages give no length, description, or captions. The time of the Session 3 frame within the recording is unknown.

USDN describes Session 3 as follows: Architecture 2030 and Minneapolis shared the city's stock assessment, "showcased a do-it-yourself building stock methodology and tool for other cities", and shared potential Minneapolis scenarios developed in late 2020 [S1].

I re-read the method, data, findings, and home pages on achieving-zero.org and the Architecture 2030 announcement. None links to a Drive file, a video, or the Excel sheet.

## The do-it-yourself method, as far as the frame shows it

The spoken steps are unknown. The sheet tabs [S2] line up with the written guide's steps (M3a). The match is my inference from tab names; no tab other than the dashboard was seen open.

| Tabs, in order | Likely purpose | Guide step (M3a) |
|---|---|---|
| Scenarios Dashboard | Set policies and read results | None in the guide |
| Instructions + Key; Data Sources and Assumptions; Methodology | Documentation | None |
| All Properties | The building list | Baseline 1–2 and 4 |
| Space Type Matching | Convert local use codes to standard types | Baseline 3 |
| Grid Mix + GHG Factors | Emissions factors | Baseline 6 |
| Fuel Mix | Fuel shares by type | Baseline 5 |
| Area Charts; Energy Charts; Emissions Charts | Baseline outputs | Sample slides |
| Population Projection; Area Projection Baseline | Growth and floor area | Projection 1–2 |
| Energy Projection Baseline; Emissions Projection Baseline | Business as usual to 2050 | Projection 3–5 |
| Emissions Projection (New …) | Name cut off; perhaps the new renewable standard | None |

Further tabs may lie beyond the edge of the screen. No visible tab is named for calibration or checking.

## The tool

- **What it is:** an Excel workbook. The one shown is titled "Minneapolis_Baseline and Projection Analysis_201216_FOR QAQC_NC Updates" [S2]. That name suggests a draft still awaiting quality checks. Whether the do-it-yourself version is the same workbook is unknown.
- **Inputs:** the tab names point to a property list, use-type matching, fuel shares, grid factors, and population. The dashboard also takes yearly percentages from 2017 to 2050. Cells are shaded cream or green; cream may mean "editable", but the key was not seen.
- **Outputs:** yearly energy and emissions to 2050, the percentage change from 2017, and a step chart of savings by policy.
- **Download:** no public link found.
- **Licence:** none found.

## The Minneapolis example

From the emissions step chart in the frame [S2], in thousand metric tons CO₂e. Abbreviations are the chart's: SFR is single-family, MFR multifamily, and COM commercial; RPS is a renewable electricity standard.

| Step | Change | Left |
|---|---|---|
| 2017 baseline | | 3,551 |
| Business as usual to 2050 | −846 | 2,705 |
| SFR phased electrification + 100% renewable electricity + new RPS | about −666 (label hidden; my subtraction) | about 2,039 |
| MFR under 50,000 sq ft, same package | −199 | about 1,840 |
| MFR over 50,000 sq ft, emissions cut by a set date + new RPS | −218 | about 1,622 |
| COM under 50,000 sq ft, phased electrification package | −136 | about 1,486 |
| "MFR (>50k ft2)" cut by a set date + new RPS | −769 | about 717 |
| New non-residential construction, % energy reduction + new RPS | −165 | about 552 |
| Extra reductions from new RPS | −76 | about 476 |

- **Check:** the dashboard states an 86.6% reduction by 2050. That gives 3,551 × 0.134 = 476. The hidden value is what makes the steps sum to this, so the two are not independent. The bar's height fits about 666.
- **Likely label error:** "MFR (>50k ft2)" appears twice. The 769 step is probably *commercial* over 50,000 sq ft (my inference).
- **Energy:** 42 million MMBtu in 2017. The energy step chart shows 0 for business as usual and for every policy label visible. A second dashboard figure, probably the 2050 energy change, reads −0.2%.
- **Grid:** one factor row falls to zero in 2030 as a percentage row reaches 100%. A second holds at 0.05901 from 2028 to 2031, then falls to 0.02354 in 2049 and zero in 2050, as its percentage goes from 60% to 100% in one year. Row labels are off screen. The values fit t CO₂e per MMBtu for 100% renewable electricity and for the new RPS (my inference).

**What the zero energy change may mean.** Either the draft energy inputs were not filled in, or electrification was modelled as a change of fuel at constant energy. The second would ignore heat pump efficiency. The frame cannot settle which, so do not report it as a finding about the method.

**Other published Minneapolis figures** [S3], read off charts except the count: 3,168 buildings over 20,000 sq ft, about 2.3% of the total, use about 58% of building energy and cause about 57% of emissions. The grid factor is about 0.119 t CO₂e/MMBtu.

## Washington, DC

Nothing. DC is not in USDN's description of Session 3 [S1], nor in the frame [S2]. Whether it is mentioned in the recording is unknown.

## What this adds to or changes in M3a

| M3a statement | Update |
|---|---|
| The Excel sheet is mentioned but was not found | A Minneapolis version was shown in December 2020. Still no download |
| The guide gives no scenario procedure | The workbook has a dashboard with yearly settings by building type and size, and reports savings policy by policy. Its formulas remain unseen |
| A policy is a change to energy intensity, fuel split, or factor for a segment and year (inference) | Consistent with the frame, not confirmed |
| No calibration is described | Unchanged. No visible tab suggests it, but the file name shows quality checking was planned |
| Annual only; no hours, peaks, or bills | Unchanged. Every visible series is yearly |
| Drive is blocked | Drive pages open; the video host does not |

## What this means for our model

| Choice | Status |
|---|---|
| Report scenario results as a step chart: baseline, business as usual, then each policy | Supported as practice [S2] |
| State the order of policies and test another; savings from overlapping policies depend on order | Judgment |
| Split segments by size as well as type; Minneapolis used 50,000 sq ft | Supported as practice [S2]; the DC threshold is open |
| Keep grid changes separate from building changes. Most Minneapolis steps bundle them, so building savings alone cannot be read | Judgment, from the chart labels |
| Model electrification through equipment efficiency, not fuel share alone | Judgment; unchanged from M3a |
| Keep sources, assumptions, use-type matching, and method as named parts of the model | Supported as practice [S2] |
| Use Minneapolis figures as calibration targets | No: draft file, modelled values |

None of this changes the choice of load method. The recording is useful, not essential.

## Gaps

| Gap | What would close it |
|---|---|
| Session 3 content: the steps, assumptions, any check against utility data, any mention of DC | Allow `drive.usercontent.google.com`, or have someone download the 353 MB file from [S2] and supply it. It would then need transcribing |
| The workbook itself, and its licence | Ask Architecture 2030 (info@achieving-zero.org) for the do-it-yourself version |

Drive playback may also need other Google video hosts; I did not test any.

## Log of attempts

All on 2026-12-23.

| Tool | URL | Result |
|---|---|---|
| curl | USDN project page; four achieving-zero.org pages; Architecture 2030 announcement | Opened. Only the USDN page links to Drive (four files) |
| curl | `https://drive.google.com/file/d/<id>/view` and `/preview`, all four files | Opened |
| curl | Preview pictures on `drive.google.com`, all four files | Opened |
| curl | https://drive.google.com/uc?export=download&id=17W1wHewYpedj5YDqrbgYs2tpjU6z0yER | Redirects to the next row |
| curl | https://drive.usercontent.google.com/download?id=17W1wHewYpedj5YDqrbgYs2tpjU6z0yER&export=download | **Blocked** (403 from the session proxy), twice, over 30 seconds apart |
| WebFetch | Session 3 `/view` page | Failed: this tool could not resolve `drive.google.com` |

Downloads of Sessions 1, 2, and 4 were not tried: they are off topic, and their pages name the same blocked host.

## Sources

| # | Title | Author / organization | Type | Date | URL | Accessed |
|---|---|---|---|---|---|---|
| S1 | Zero Cities Project | USDN | Non-profit web page | n.d. | https://www.usdn.org/projects/zero-cities-project.html | 2026-12-23 |
| S2 | 12.18.20 Zero Cities Webinar - Building Stock Assessments and Decarbonization Roadmaps (**preview frame and file page only; not watched**) | USDN, with Architecture 2030 and Minneapolis | Video | 2020-12-18 (from title) | https://drive.google.com/file/d/17W1wHewYpedj5YDqrbgYs2tpjU6z0yER/view | 2026-12-23 |
| S3 | Zero Cities Project Data & Analysis (big-building and grid charts) | Architecture 2030 | Non-profit data page | Charts Aug 2019 (per M3a) | https://www.achieving-zero.org/zero-cities-project/data/ | 2026-12-23 |
