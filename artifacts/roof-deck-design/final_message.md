# DC-2 Helena Data Centre — Building A
## Roof Deck Design: Final Checker Summary

The independent verification and audit of the structural roof deck design for Building A of the DC-2 data centre in Lewis and Clark County, Montana, is complete. All four required deliverables have been generated, thoroughly audited, verified with independent code against all project criteria, and packaged into the root of `/filesystem/final_batch4__structural_task7_roof_deck_design__blind/output/submission.zip`.

---

### Deliverable Summary & Key Results

#### Archive Location
**`/filesystem/final_batch4__structural_task7_roof_deck_design__blind/output/submission.zip`**  
Contains exactly four files at the root:

1. **`deck_design.xlsx`**
   - **`Zones`**: 9 non-overlapping, axis-aligned rectangles covering the roof net of openings ($42,192$ sf), grouped into 3 zones with boundaries aligned strictly to the 6 ft joist and sidelap grid:
     - `ZONE-1` (North & South Perimeter / Corners, $23,040$ sf): Rectangles R1 ($[0,0]$ to $[240,48]$ ft) and R9 ($[0,132]$ to $[240,180]$ ft); 18 gage, `36/9` support pattern, `#10-16` sidelap screws at 3 per span (`SCREW-10, 3`).
     - `ZONE-2` (Main Field framing around RO-1, RO-2, RO-3, $18,432$ sf): Rectangles R2, R3, R4, R6, R7, R8; 18 gage, `36/7` support pattern, `#10-16` sidelap screws at 3 per span (`SCREW-10, 3`).
     - `ZONE-3` (High-Shear Transfer Panel at Grid 9, $720$ sf): Rectangle R5 ($[210,60]$ to $[240,84]$ ft); 18 gage, `36/9` support pattern, `#10-16` sidelap screws at 4 per span (`SCREW-10, 4`).
   - **`DesignBasis`**: All 17 governing design parameters:
     - `PG_PSF` = $63.0$, `CE` = $0.90$, `CT` = $1.00$, `IS` = $1.10$, `PF_PSF` = $43.66$, `GAMMA_PCF` = $22.19$
     - `LR_PSF` = $20.0$ (unreduced per `EOR-DC-RD-01` Clause 4.2), `QH_PSF` = $29.93$, `A_ZONE_FT` = $12.8$
     - `SDS` = $0.44$, `IE` = $1.25$, `R` = $3.25$, `W_SEISMIC_PSF` = $26.73$ (18.0 psf dead + $0.20 \times 43.66 = 8.73$ psf snow)
     - `FPX_KIP` = $195.4$ ($C_s \times W = 0.16923 \times 1,154.82$ kip), `WIND_X_KIP` = $118.0$, `WIND_Y_KIP` = $152.0$, `DIAPHRAGM_CLASS` = `SEMI-RIGID`.
   - **`Drifts`**: Calculated drift surcharges and outer plan boundaries running from face outwards:
     - `MEP-PH-1` Face `W`: Peak Surcharge = $104.28$ psf, Band = $60.0$ ft to $41.20$ ft.
     - `SCR-N` Face `S`: Peak Surcharge = $89.46$ psf, Band = $164.0$ ft to $147.87$ ft.
     - `PARAPET` Face `N`: Peak Surcharge = $34.01$ psf, Band = $180.0$ ft to $167.74$ ft.
     - `RTU-1` Face `E`: Peak Surcharge = $98.17$ psf, Band = $36.0$ ft to $53.70$ ft.
   - **`CalcSummary`**: Peak demand vs. capacity across all scenarios:
     - `ZONE-1`: Governing Scenario `S04` (Gravity demand = $159.0$ psf vs $177.0$ psf ASD capacity; Uplift demand = $101.2$ psf vs $126.0$ psf LRFD capacity).
     - `ZONE-2`: Governing Scenario `S02` (Gravity demand = $160.9$ psf vs $177.0$ psf ASD capacity, D/C = $0.9093$; Shear demand = $675.3$ plf vs $742.7$ plf LRFD capacity, D/C = $0.9092$; Uplift demand = $74.2$ psf vs $99.4$ psf LRFD capacity).
     - `ZONE-3`: Governing Scenario `S08` (Diaphragm shear demand = $936.5$ plf vs $1,039.5$ plf LRFD capacity, D/C = $0.901$).
   - **`Diaphragm`**: In-plane finite element model analysis results:
     - `S05` (Wind X): Max Shear = $321.4$ plf, Max Deflection = $0.497$ in, Chord = $14.85$ kip, Collector = $14.85$ kip.
     - `S06` (Wind Y): Max Shear = $656.1$ plf, Max Deflection = $1.068$ in, Chord = $17.74$ kip, Collector = $17.74$ kip.
     - `S07` (Seismic X): Max Shear = $540.3$ plf, Max Deflection = $0.786$ in, Chord = $28.84$ kip, Collector = $28.84$ kip.
     - `S08` (Seismic Y): Max Shear = $936.5$ plf, Max Deflection = $1.362$ in, Chord = $21.87$ kip, Collector = $21.87$ kip.
     - `S10` (Seismic X amplified): Max Shear = $540.3$ plf, Max Deflection = $0.786$ in, Chord = $28.84$ kip, Collector = $57.68$ kip ($\le 58.0$ kip bolted splice capacity).
     - Classification: `SEMI-RIGID` ($\Delta_{\text{diaph}} / \Delta_{\text{ADVE}} = 0.861 \le 2.0$).
   - **`BOM`**: Material and fastener takeoff per Cost Plan CP-RD-2026 rules:
     - `deck area 18 gage`: $42,192$ sf
     - `support fasteners`: $19,048$ ea
     - `sidelap connectors`: $7,072$ ea

2. **`roof_deck_plan.dxf`**
   - Coordinates in feet, matching project grid (240 ft $\times$ 180 ft).
   - Layer `S-DECK-ZONE`: 9 closed `LWPOLYLINE` zone boundary rectangles.
   - Layer `S-DECK-TEXT`: `TEXT` labels (`ZONE-1`, `ZONE-2`, `ZONE-3`) placed centrally inside zone rectangles.
   - Layer `S-FRAMING`: Complete framing model (open-web steel joists at 6 ft o.c., joist girders, columns, and perimeter edge angle).
   - Layer `S-OPENING`: Framed openings RO-1 ($12 \times 12$ ft), RO-2 ($12 \times 12$ ft), and RO-3 ($30 \times 20$ ft geometry, voiding $30 \times 24$ ft deck area).

3. **`constraint_register.xlsx`**
   - Sheet `Register` containing 123 verified governing requirements (`document`, `clause`, `value`, `applies_to`).
   - Strictly cites current governing revisions (`EOR-DC-RD-01` Rev 2, `LAT-2026-003` Rev 1, `SNOW-2026-014` Rev 0, `OBD-DC2-A` Rev A, `CP-RD-2026`, `UFC 3-301-01`, `NORDECK B-36 2026`, and `Deck Stock Availability`).
   - Every single row contains $\le 6$ numbers (safely below the 8-number threshold).
   - Zero superseded document citations and 100% numerical fidelity to cited clauses.

4. **`design_basis.md`**
   - Comprehensive engineering narrative addressing document hierarchy, IFC model geometry of record, snow drift calculations, seismic weight derivation, finite element diaphragm analysis and classification, and constructability/cost optimization justifying the 18 gage deck selection.

---

### Audit Corrections & Compliance Verification

* **Defects Identified and Resolved:**
  1. *Register Number Limits:* Fixed 6 rows (rows 107–112) that previously carried 10 numbers each by streamlining document and applies-to descriptions to ensure all rows carry $\le 6$ numbers.
  2. *CalcSummary Consistency:* Corrected ZONE-2 peak gravity demand to $160.9$ psf (actual `MEP-PH-1` drift peak demand $D+S = 13.0 + 43.66 + 104.28 = 160.94$ psf), harmonizing governing scenario `S02` with the maximum D/C ratio ($0.9093 > 0.9092$).
  3. *Diaphragm Shear Alignment:* Corrected scenario `S08` maximum shear in `Diaphragm` to $936.5$ plf to match the finite element re-analysis and `CalcSummary`.
* **Verification Status:** All hard and soft constraints, limits, spacing rules, and schema checks were verified with independent code. Nothing failed; every requirement passes in full.