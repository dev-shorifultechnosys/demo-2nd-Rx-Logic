# RxLogix V29 — Continuous Flow / Final QA Package
26 December 2026 · Private English/Japanese second-submission prototype

## Visual and animation update
Based on V28 and the supplied full-length homepage capture. V26, V27 and V28 were left unchanged. Retains the white open hero architecture, official logo, existing logo-sampled orange/green accents, visible exact seven-word English headline, two primary actions, the four clickable 3 × 14 × 8 × 1 numbers immediately below the hero, and eight compact domain-icon tiles. Domain card boundaries have slightly increased contrast.

The diagram now uses a synchronized 7.2-second repeating CSS sequence: intelligence-layer highlight → central packet and horizontal split → all three core product highlights → vertical branches and horizontal merge → PV DataHub highlight → repeat. The labels, nodes and static connection lines remain visible at every stage. All six existing architecture links retain their destinations. A real, bilingual Pause animation / Resume animation button freezes and resumes the entire timeline. Reduced motion turns the decorative movement off completely. Without JavaScript, the schematic remains static and fully navigable. The animation suspends while offscreen or its tab/window is hidden and resumes when visible, unless explicitly paused by the visitor. The visual flow is an illustrative architecture—not a live transaction, AI inference, or a representation of automated regulatory/safety decisions.

## Actual checks
| Check | Result |
|---|---|
| Page-by-page structural/semantic matrix | PASS — 148/148 canonical pages, 51,984 checks; 74 EN and 74 JA; no reported errors |
| Continuous-flow markup/CSS and inherited home semantics | PASS — 823 assertions |
| Motion control fixture | PASS — 138 assertions; EN/JA pause/resume, offscreen/hidden tab, reduced-motion change, explicit pause retention, missing API fallback |
| Inherited product/domain structure | PASS — 505 assertions |
| Strict offline file navigation | PASS — 25,702 file references, 696 anchor fragments, 20,984 clickable local links, 148 language toggles and 4,144 module menu links |
| All-route static QA | PASS — 25,376 internal reference checks, 688 anchors, 1,166 alt checks |
| Local HTTP regression | PASS — 374 requests, 148 pages, 69 assets, MP4/WebM range responses, missing/private-route checks |
| CSS asset path and raster integrity | PASS — 3 local CSS URLs, 26 raster files |
| JavaScript syntax | PASS — 8 shipped runtime JavaScript files |
| Media and captions | PASS — full local decode of all 3 video files, bilingual VTT timing within duration; 1280 × 720 video |
| Navigation controller | PASS — 53 assertions |
| Workflow controller | PASS — 216 assertions |
| Career filter controller | PASS — 24 assertions |
| Calculator controller | PASS — 36 assertions; current annual/accumulated values checked in EN/JA |
| Product image zoom | PASS — 20 assertions |
| Deferred video | PASS — 4 controller paths |
| Customer-logo rail and inline brand film | PASS — 40-second simulated rail loop, pause/reduced motion/focus/visibility and film controller fixture |
| Core product filtering and calculator totals | PASS — current EN/JA fixture: 14/3/4/5/4/1 module selection and annual/accumulated values |
| Version change verification | PASS — 146 inner-page HTML files and 4 supplementary HTML documents unchanged apart from new homepage-scoped CSS reference; all 67 inherited asset files byte-identical |
| Representative palette text contrast | PASS — 5 tested pairs, 6.00:1 to 14.19:1 (not a full contrast/accessibility review) |
| Actual rendered desktop/mobile browser matrix | NOT COMPLETED — no Chromium executable in this environment. 0 browser-render checks. |

The full per-page results (heading, language, checks and errors) are recorded in `v29-all-pages-audit.json`. The source-level tests do not prove browser geometry, native keyboard behavior, actual animation playback, assistive-technology compatibility, or linguistic accuracy. A legacy calculator test expected only accumulated values; the current implementation correctly displays annual and accumulated figures, verified by the updated fixture. The static video audit accommodates HTML4 parser nesting of HTML5 void source/track tags; actual caption files are present and timing/decoding checks pass.

Both workbook sheets reviewed and exact 113 Functionality and Acceptance criteria texts matched. All 113 states remain Proposed (0 Accepted). See V29-WORKBOOK-TRACE.md. No raw workbook included in the ZIP. Earlier QA files are historical evidence only.

## Final acceptance gates
- Run the included `source/v29-browser-qa.cjs` with an installed Chromium/Playwright, at full matrix widths. It checks layout, loaded assets and real animation second-cycle continuation, pause/resume and reduced motion; it has not been executed successfully here.
- Manually inspect both homepages and inner-page layouts, test touch/keyboard and actual video/captions, obtain native Japanese review, and run the specified 10-second comprehension and four-of-five visitor tests for each device type.
- Approve supplied logo palette, historical product/customer artwork and illustrative imagery, office/leadership data, all company and product claims, translations, content, legal/privacy, authorized CRM and safety reporting. No actual production service, deployment, real external link verification or user acceptance is claimed.
