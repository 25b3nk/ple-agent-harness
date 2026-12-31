### Final Summary: Conveyance Study for 13.8 kV Site Distribution
**Solicitation FA4610-26-R-0031 | Pacific Crest Space Force Annex, Los Angeles County, California**  
**Deliverable Archive:** `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip`

---

### 1. Deliverables and Locations

The completed, independently verified study package is located at `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip`. The archive contains the following two deliverables at its root:

1. **`conveyance_study.xlsx`**:
   - Built in strict compliance with `templates/conveyance_study_TEMPLATE.xlsx` containing all 11 required sheets: `Items`, `Segments`, `Structures`, `Pulls`, `Alternatives`, `Takeoff`, `LaborRates`, `EquipmentRates`, `Markups`, `Register`, and `Findings`.
   - Contains **live Excel formulas** for columns `direct_cost_usd` through `cost_per_lf_usd` in `Alternatives` referencing take-off lines and the `Markups` sheet, and live formulas for `loaded_rate_usd` in `LaborRates`.
   - Prices every required conveyance type across all items (34 alternatives total) and presents the fully compliant, cost-effective recommended designs.

2. **`conveyance_study_report.md`**:
   - Comprehensive engineering conveyance study report detailing the project background, executive summary, recommended design matrix, bottom-up estimating basis, wage determination and payroll burden derivations, fuel/FOG-adjusted equipment rates, material waste and BLS PPI indexing, criteria admissibility evaluations, short-circuit withstand checks, pulling calculations, complete Requirements Register, and documented Findings on Government-Furnished Documents.

---

### 2. Defect Resolution and Corrections Applied

During independent engineering verification against the governing criteria, contract documents, and site surveys, the following defects in the initial deliverables were identified and corrected:

1. **Tree Protection Zone Clearance Violation on Feeder F4 (Item C06)**:
   - *Issue*: C06 Segment 1 was initially routed straight south along $x = 180.0$, encroaching into the 14-foot Tree Protection Zone (TPZ) of retained 14-inch DBH Jacaranda tree `T-208` located at $(170.0, 395.0)$ (separation was only 10.0 ft, violating PCSFA-IEDS Section 4.14).
   - *Resolution*: Re-routed Segment 1 from the SS-1 F4 duct stub-out at $(180.0, 480.0)$ south to $(180.0, 440.0)$, east to $(210.0, 440.0)$, south along $x = 210.0$ to $(210.0, 220.0)$, and east along $y = 220.0$ to $(740.0, 220.0)$, relocating manhole `MH-61` to the turn at $(210.0, 220.0)$. This maintains a 40.0-foot clearance from tree `T-208` (well outside the 14-foot TPZ), preserves the exact same segment length (820.0 LF) and total route length (1,970.0 LF), keeps all take-off quantities identical, and passes pulling tension and SWBP limits.
   - *Documentation*: Added finding `FND-04` documenting drawing C-101's omission of tree `T-208` and the application of arborist tree survey TS-24-0117 per the PCSFA-IEDS Section 1.3(7) order of precedence.

2. **Jam Ratio Reporting on Indoor Feeder A-3 (Item C05)**:
   - *Issue*: The preliminary report asserted that the jam ratio of 3.08 for 3-1/C 500 kcmil conductors in 5-inch RMC was "outside the 2.8–3.2 jamming range," which was incorrect ($2.8 < 3.08 < 3.2$).
   - *Resolution*: The report text was corrected to accurately identify that $D/d = 5.047 / 1.64 = 3.08$ falls within the jamming range, and documented the required engineering mitigations: 36-inch radius factory sweeps and intermediate pull boxes per PCSFA-IEDS Sections 4.11 and 5.3 to prevent wedging during installation, as 5-inch RMC is the maximum standard trade size authorized under RFP Section 3.8 and Labor Unit Database code `RMC-5`.

3. **Requirements Register Expansion**:
   - Expanded the `Register` sheet to record the governing sidewall bearing pressure limit (600 lb/ft per approved submittal SUB-33 71 02-07 Item 2), maximum conductor pulling tension limit (0.006 lb/cmil on two conductors per TD-15AL-133 Section 4.1), maximum 40% conduit fill limit (Section 4.6), and minimum ductbank cover and spare duct requirements (UFC 3-550-01 Section 3-11.2.2 and UFGS 33 71 02 Section 3.7.9).

---

### 3. Key Technical and Cost Results

| Item | Feeder & Description | Recommended Conveyance | Cable Size & Sets | Design Current | Governing Ampacity | Route Length | Total Project Cost | Cost / LF |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **C01** | Feeder F1: SS-1 Bus A to MB-1 MSG-A | **CEDB** | 2 sets of 3-1/C 500 kcmil Al | 640 A | 360.4 A/set (720.8 A total) | 940.0 LF | $469,718.60 | **$499.70/LF** |
| **C02** | Feeder F2: SS-1 Bus B to MB-1 MSG-B | **CEDB** | 2 sets of 3-1/C 500 kcmil Al | 560 A | 360.4 A/set (720.8 A total) | 1,110.0 LF | $481,934.88 | **$434.18/LF** |
| **C03** | Feeder F3: SS-1 Bus A to CUP-1 SWG-C1 | **CEDB** | 1 set of 3-1/C 500 kcmil Al | 400 A | 461.3 A/set (461.3 A total) | 490.0 LF | $123,825.38 | **$252.70/LF** |
| **C04** | Feeder CF-2: CUP-1 SWG-C1 to LS-2 | **CEDB** | 1 set of 3-1/C 250 kcmil Al | 60 A | 330.5 A/set (330.5 A total) | 1,340.0 LF | $383,676.26 | **$286.33/LF** |
| **C05** | Feeder A-3: MB-1 MSG-A to USS-A1 | **RMC** | 1 set of 3-1/C 500 kcmil Al | 200 A | 245.0 A/set (245.0 A total) | 400.0 LF | $118,177.09 | **$295.44/LF** |
| **C06** | Feeder F4: SS-1 Bus B to GH-1 | **CEDB** | 1 set of 3-1/C 250 kcmil Al | 40 A | 330.5 A/set (330.5 A total) | 1,970.0 LF | $483,862.51 | **$245.62/LF** |
| **C07** | Feeder CF-1: CUP-1 SWG-C1 to W-3 | **CEDB** | 1 set of 3-1/C 250 kcmil Al | 120 A | 330.5 A/set (330.5 A total) | 880.0 LF | $248,085.05 | **$281.91/LF** |

- **Criteria Admissibility**: Concrete-encased ductbank (CEDB) is the sole permitted conveyance for all site circuits (`C01`–`C04`, `C06`, `C07`) under PCSFA-IEDS Section 4.2 and UFC 3-550-01 Section 3-11.2.1. Unencased conduit (UEDB) and direct-buried cable (DBC) are barred by PCSFA-IEDS Section 4.2; directional boring (HDD) as an entire-run method is prohibited by Section 4.3 and UFC 3-550-01 Section 3-11.4.1; and overhead lines (OH) are barred inside the congested industrial area by Section 4.1. For indoor circuit `C05`, Rigid Metal Conduit (RMC) is the sole permitted conveyance: cable tray is physically barred by the 14-inch ceiling clearance in Corridor COR-1D (18 inches required per IEDS Section 5.1), EMT is prohibited for $>600\text{ V}$ by UFGS 26 20 00 Section 3.1.6.7, and ladder tray is prohibited by UFC 3-520-01 Table 3-1.
- **Short-Circuit Fault Withstand**: Evaluated at 0.5 s clearing time per the Protective Device Settings Schedule Rev D. 500 kcmil Al withstands 33.3 kA (exceeding 16.5 kA available at SS-1 and 15.8 kA at MSG-A); 250 kcmil Al withstands 16.6 kA (exceeding 16.5 kA at SS-1 and 14.2 kA at SWG-C1). 250 kcmil is the minimum allowable conductor size for `C04`, `C06`, and `C07`.
- **Cable Pulling Performance**: All 27 pulls pass criteria: maximum pulling tension is 2,150 lb (allowable 6,000 lb / 3,000 lb); maximum sidewall bearing pressure is 89.2 lb/ft (allowable 600 lb/ft per approved submittal SUB-33 71 02-07); conduit fills are $\le 31.7\%$ (allowable 40%).
- **Findings on Government-Furnished Documents**:
  - `FND-01`: Set `area_cost_factor_applied = 1.0` in accordance with UFS 3-701-01 Chapter 4, disallowing the MILCON ACF (1.16) on bottom-up estimates with local wage determinations and quotes.
  - `FND-02`: Used Feeder F1 design current of 640 A from Protective Device Settings Schedule Rev D, governing over one-line diagram E-001 (560 A) per PCSFA-IEDS Section 1.3(4).
  - `FND-03`: Used water main W-12 top of pipe depth of 56 in from certified survey SUE-24-0117, governing over C-101 callout (72 in) per PCSFA-IEDS Section 1.3(5).
  - `FND-04`: Incorporated retained Jacaranda tree T-208 (14" DBH) at $(170, 395)$ from arborist survey TS-24-0117, governing over drawing C-101 per PCSFA-IEDS Section 1.3(7), and routed C06 Segment 1 outside its 14-ft TPZ.

Nothing remains failing or unresolved; the submission package is complete and verified.