# Final Submittal Summary — Building A2 Lateral Package

**Project:** Northern Divide Data Campus, Building A2 · Lewis and Clark County, Montana  
**Package:** Roof Diaphragm Shears and Perimeter Shear Wall Loads for Wind  
**Deliverable Archive:** `/filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind/output/submission.zip`

---

## Deliverables Summary and Verification Status

The submittal archive `output/submission.zip` has been prepared, independently verified, and tested against all governing project criteria. It contains exactly the five required deliverable files:

### 1. `lateral_schedule.xlsx` (Nine Worksheets)
* **`DeckZones`** (12 rows): Zone IDs Z11–Z43, assigned deck codes (`D22-36/4-4`, `D22-36/7-2`, `D22-36/7-4`), effective shear stiffnesses $G'$ ($22.90$ to $32.60\text{ kip/in}$; $26.33\text{ kip/in}$ in mechanical bay Z22 for 4 ft joist spacing), ASD shear capacities ($527.7$ to $842.6\text{ plf}$), net zone areas, and costs. Exactly 3 distinct deck types are specified ($\le 4$ limit per OBD 4.6).
* **`ChordSchedule`** (12 rows): Boundary chords (C-S, C-N1, C-N2, C-E, C-E2, C-W), drag collectors (K-N2, K-E2), and opening collectors (O-S, O-N, O-W, O-E), section codes, lengths, and installed steel costs.
* **`Piers`** (73 rows): Set-out and properties for all 73 active cantilever piers across 63 panels ($s_0$, $s_1$, width $\ge 2.0\text{ ft}$, thickness, top elevation, cantilever stiffness $k$, deck embeds count, and tie-down requirement).
* **`ShearWalls`** (72 rows): ASD roof-level line loads ($w_{\text{line}}$ in plf) and reactions ($R$ in kips) across all 12 wind scenarios (W01–W12) and 6 wall lines (S, E, N2, E2, N1, W).
* **`Diaphragm`** (216 rows): ASD diaphragm unit shears at quarter-point report stations (0.25, 0.50, 0.75) for all wall lines across all 12 scenarios.
* **`Chords`** (144 rows): Peak axial bar forces on all chord and collector lines across all 12 scenarios.
* **`Drift`** (24 rows): Maximum relative diaphragm deflections for both global axes (X and Y) relative to their resisting supports across all 12 scenarios. All deflections are strictly within the $0.55\text{ in}$ criteria limit.
* **`Convergence`** (3 rows): DIAPH-MT mesh convergence across levels L1 ($H = 10.0\text{ ft}$), L2 ($H = 5.0\text{ ft}$), and L3 ($H = 2.5\text{ ft}$), verifying relative change in Line W reaction under scenario W01 is $0.20\%$ (far below the $5.0\%$ criteria limit).
* **`Cost`** (8 cost item rows): Itemised package installed cost summing to **$236,492.90**, well below the Owner's Basis of Design $310,000.00 cost cap.

### 2. `diaphragm_plan.dxf` (Plan View Drawings)
* Placed on the building grid in feet, containing all seven required layers: `S-GRID`, `S-DIAP-ZONE`, `S-CHRD`, `S-COLL`, `S-DIAP-SHEAR`, `S-WALL-REAC`, and `S-ANNO-TEXT`.
* Displays both **TRANSVERSE** (North-South wind, scenario W01) and **LONGITUDINAL** (East-West wind, scenario W07) plan layouts side-by-side with complete grid bubbles (A–G, 1–6), deck zone boundaries, chord and collector lines, quarter-point unit shears, wall reactions, and an explicit note on its face that all loads are Allowable Stress Design (ASD) on load combination $0.6W$.

### 3. `constraint_register.xlsx` (Requirement Traceability Register)
* Worksheet `Register` contains 78 fully indexed, verified requirement rows with columns `document, clause, requirement, value, units, items`.
* Covers all 36 constraint families (including all 22 hard families) with 100% precision.
* Strictly cites governing, active project documents (EOR-NDDC-A2-S01 Rev 2, WT-2026-07, TS-2026-02, NDDC-AHJ-014, ALTA-2025-77, SR-2026-118, CDS-B36, KRS-CH, KRS-CN, OBD-NDDC-A2, SJ-201, S-201, Spec 01 33 00). Zero superseded revisions or non-corpus documents are cited.

### 4. `calculations.pdf` (Calculation Package)
* A 7-page calculation package on $8\frac{1}{2} \times 11$ portrait sheets with running headers and footers ("Page X of 7").
* Complete coverage of Cover & ASD basis declaration, Design Basis summary, Wind Pressures & Facade Patch rules, Parapet Cantilever transfer mechanics ($105.4\%$ transfer for typical parapet, $114.3\%$ for screen wall), DIAPH-MT 1.0 formulation, VE-1 benchmark reproduction table, mesh convergence study, Roof Deck & Chord design tables, Perimeter Shear Wall analysis, Drift & Serviceability checks, Stability / Tie-down checks, Embeds take-off, and Cost summary with Delegated Engineer certification.

### 5. `design_basis.md` (Design Basis Narrative)
* Carries Table 1 with the exact required item identifiers (`Kzt`, `Ke`, `q_h_psf`, `screen_wall_top_ft`, `asbuilt_opening_panel`, `asd_combination`, `omega_d`, `analysis_method`, `mesh_level`).
* Carries Table 2 detailing the governing wind scenario for each exterior wall line.
* Comprehensive prose narrative detailing all resolved document conflicts (Criteria Rev 0 vs. Rev 2; PC-S01 schedule vs. 2026 federated model & scan report SR-2026-118; Hall B lateral study vs. Building A2; Architectural Plan Rev A vs. Rev C).

---

## Key Technical & Performance Results

* **Wind Loading & Environment:**
  - Exposure Category C, Risk Category III, $V = 115\text{ mph}$ (3-second gust), $K_d = 0.85$.
  - Site topographic factor $K_{zt} = 1.19$ applied over the entire building footprint.
  - Ground elevation factor $K_e = \exp(-0.0000362 \times 3941.02) = 0.8670$ (site benchmark BM-2 at $3,941.02\text{ ft}$ NAVD 88).
  - Velocity pressures: $q_h = 28.74\text{ psf}$ at mean roof height ($h = 28.0\text{ ft}$); $q_{p,31} = 29.37\text{ psf}$ at typical parapet top ($31.0\text{ ft}$); $q_{p,36} = 30.31\text{ psf}$ at mechanical screen wall top ($36.0\text{ ft}$).
* **DIAPH-MT Solver & Benchmark VE-1:**
  - Verification Example VE-1 targets reproduced with exact agreement across all eight criteria targets (240 elements, 273 nodes, $F_Y = 20.00\text{ k}$, reactions $R_{x=0} = R_{x=100} = 10.00\text{ k}$, peak unit shear $= 185.2\text{ plf}$, peak chord force $= 2.57\text{ k}$, peak displacement $= 0.1669\text{ in}$).
  - Mesh convergence relative change between L2 ($H = 5.0\text{ ft}$) and L3 ($H = 2.5\text{ ft}$) is **$0.20\%$** ($\le 5.0\%$ criteria limit).
* **Roof Diaphragm Serviceability & Acceptance:**
  - Maximum relative diaphragm deflection is **$0.5085\text{ in}$** in Y (scenario W01) and **$0.2926\text{ in}$** in X (scenario W07), strictly within the OBD 4.4 / Criteria 8.2 limit of $\mathbf{0.55\text{ in}}$.
  - Maximum cantilever pier drift is **$0.0529\text{ in}$**, well below the $h/400 = \mathbf{0.840\text{ in}}$ limit.
  - Peak ASD diaphragm unit shear demand is $709.6\text{ plf}$ in Zone Z33 (ASD capacity $842.6\text{ plf}$, $\text{DCR} = 0.84$), with all other zones having $\text{DCR} \le 0.77$.
* **Chords and Collectors:**
  - C-E2 carries **PL12x1** ($A = 12.0\text{ in}^2$, allowable compression $216.0\text{ kips}$) to distribute re-entrant notch shear along Line E2.
  - C-N2 carries **PL4x3/8** ($A = 1.50\text{ in}^2$, allowable compression $27.0\text{ kips}$).
  - All other lines carry **PL3x3/8** ($A = 1.125\text{ in}^2$, allowable compression $20.3\text{ kips}$).
  - Peak ASD chord bar force is $24.25\text{ kips}$ on C-E2 ($\text{DCR} = 0.11$).
* **Perimeter Shear Walls & Foundations:**
  - Governing wind scenarios: Line S: **W07** ($33.29\text{ kips}$); Line E: **W10** ($20.59\text{ kips}$); Line N2: **W03** ($21.71\text{ kips}$); Line E2: **W01** ($46.76\text{ kips}$); Line N1: **W08** ($30.34\text{ kips}$); Line W: **W01** ($48.03\text{ kips}$).
  - Base shear demand across all 63 panels is within the Type B1 base connection capacity of $1.40\text{ kips/ft}$ (zero failures; E201 peak shear = $13.54\text{ kips} < 14.00\text{ kips}$).
  - Overturning stability check ($0.6D + 0.6W$) identifies 16 panels requiring Type T1 base tie-down assemblies ($88.0\text{ kips}$ capacity); all 16 satisfy stability ($M_{\text{OT}} \le M_R + 88 \cdot L$).
  - Sized for spacing ($\le 8\text{ ft o.c.}$) and roof-level shear demand ($4.20\text{ kips}$ capacity), requiring **199 embeds** across the building.
* **Package Installed Cost:**
  - Roof Deck (39,600 sf across 3 deck types): $\$141,856.00$
  - Chord Steel (PL3x3/8, PL4x3/8, PL12x1): $\$18,621.90$
  - Deck Embeds (199 Type E1): $\$36,815.00$
  - Base Tie-Downs (16 Type T1): $\$39,200.00$
  - **Total Package Installed Cost:** **$\$236,492.90$** ($\$73,507.10$ / $23.7\%$ under the $\$310,000.00$ cost cap).

The task is complete and all deliverables in `output/submission.zip` are checked, consistent, and ready for EOR approval.