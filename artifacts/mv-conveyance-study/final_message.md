### Final Summary: Pacific Crest Space Force Annex 13.8 kV Site Distribution Conveyance Study

**Solicitation:** FA4610-26-R-0031  
**Project:** PCSFA 24-0117 — Mission Support Facility MB-1 and Central Utility Plant CUP-1, 13.8 kV Site Distribution  
**Location:** Pacific Crest Space Force Annex, Los Angeles County, California  
**Study Date:** September 15, 2026  
**Status:** 100% Complete, Fully Checked, and Verified  

---

### Deliverable Package and Location

**Archive File:**  
`/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip`

**Archive Contents (at Zip Root):**
1. `conveyance_study.xlsx` — Complete 11-sheet engineering and cost estimating workbook conforming strictly to `templates/conveyance_study_TEMPLATE.xlsx`:
   - `Items` (7 records): Feeder sizing, sets, design currents, governing ampacities, route lengths, and live formulas linking to total project costs and unit costs per linear foot.
   - `Segments` (35 records): Recommended polyline geometry, installation methods (`CE`, `HDD`, `JB`, `OH`, `RMC`), cover depths, duct arrangements (5" EB-20 PVC, 25%+ spares), structural reinforcement, OSHA soil classifications (`B`, `C`), protective systems (1:1 and 1.5:1 sloping), and dewatering.
   - `Structures` (22 records): Positions, dimensions, guys, and dead-ends for 12 precast standard manholes (`MH`), 9 wood utility poles (`POLE`, `RISER_POLE`), and 1 NEMA 1 indoor pull box (`PULLBOX`).
   - `Pulls` (21 records): Complete cable pulling tension, sidewall bearing pressure, conduit fill, and jam ratio calculations for every pull segment.
   - `Alternatives` (34 records): Full evaluation of all mandated conveyance types across all seven circuits (`CEDB`, `UEDB`, `DBC`, `HDD`, `OH` for site items; `RMC`, `EMT`, `TRAY-EN`, `TRAY-LD` for C05) with governing criteria clauses, take-off roll-ups, and live formulas for `direct_cost_usd` through `cost_per_lf_usd`.
   - `Takeoff` (394 records): Bottom-up line-item quantities, man-hours, labor dollars, equipment dollars, material dollars, and subcontract dollars.
   - `LaborRates` (9 craft records): Base, Davis-Bacon fringe, statutory burden (FICA 7.65%, FUTA 0.6%, CA SUI 3.4%, California Workers' Comp classes 7538, 5190, 6218), and live formulas for `loaded_rate_usd`.
   - `EquipmentRates` (10 records): USACE EP 1110-1-8 Region VII rates adjusted for jobsite fuel prices ($4.38/gal off-road diesel, $5.12/gal gasoline) and rental quotes (RQ-26-0419).
   - `Markups` (9 records): Programmed markups and factors (`jooh_pct` = 0.095, `hooh_pct` = 0.045, `profit_pct` = 0.0795 via weighted guidelines, effective `bond_rate_pct` = 0.012294, `escalation_factor` = 1.019388, `contingency_pct` = 0.05, `sioh_pct` = 0.057, `area_cost_factor_applied` = 1.0, `wage_determination` = 'CA20260022 Mod 2').
   - `Register` (18 records): Governing clauses from UFC 3-550-01, UFC 3-520-01, UFC 3-501-01, PCSFA-IEDS Rev 3, OSHA Subpart P, and approved submittals.
   - `Findings` (6 records): Document discrepancies identified and engineering corrections applied.
2. `conveyance_study_report.md` — Full engineering study report presenting detailed technical evaluations, route descriptions, sizing justifications, cable pulling safety verifications, criteria register, document findings, and complete cost comparison tables for all 34 evaluated alternatives.

---

### Key Study Results and Recommendations

Among the conveyances permitted by the governing criteria, the design-build team selected the compliant conveyance with the lowest total project cost estimated in accordance with UFC 3-740-05 and RFP Section 01 11 00 (Amendment 0002):

| Item | Feeder | Source Terminal | Destination Terminal | Recommended Type | Cable / Conductor Size | Sets | Design Current | Governing Ampacity | Route Length | Total Project Cost | Cost / LF |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **C01** | F1 | SS-1 Bus A (Stub-out F1) | MB-1 MSG-A (ER-A) | **CEDB** | 500 kcmil Al | 2 | 640 A | 360.4 A/set | 870.0 LF | **$318,315.09** | **$365.88/LF** |
| **C02** | F2 | SS-1 Bus B (Stub-out F2) | MB-1 MSG-B (ER-B) | **CEDB** | 500 kcmil Al | 2 | 560 A | 331.5 A/set | 1,176.5 LF | **$430,214.87** | **$365.67/LF** |
| **C03** | F3 | SS-1 Bus A (Stub-out F3) | CUP-1 Switchgear SWG-C1 | **CEDB** | 350 kcmil Al | 1 | 400 A | 410.1 A/set | 424.9 LF | **$130,886.02** | **$308.04/LF** |
| **C04** | CF-2 | CUP-1 Switchgear SWG-C1 | Lift Station LS-2 (TX-LS2) | **CEDB** | 250 kcmil Al | 1 | 60 A | 330.5 A/set | 1,241.3 LF | **$376,326.46** | **$303.17/LF** |
| **C05** | A-3 | MB-1 Switchgear MSG-A | Unit Substation USS-A1 | **RMC** | 500 kcmil Al | 1 | 200 A | 245.0 A/set | 402.4 LF | **$118,409.12** | **$294.26/LF** |
| **C06** | F4 | SS-1 Bus B (Stub-out F4) | Gate House GH-1 (TX-GH1) | **OH** | 1/0 ACSR (Raven) | 1 | 40 A | 196.0 A/set | 1,964.9 LF | **$143,462.36** | **$73.01/LF** |
| **C07** | CF-1 | CUP-1 Switchgear SWG-C1 | Warehouse W-3 (TX-W3) | **CEDB** | 250 kcmil Al | 1 | 120 A | 345.1 A/set | 680.0 LF | **$256,818.48** | **$377.67/LF** |
| **Total** | | | | | | | | | **6,759.9 LF** | **$1,774,432.40** | **$262.49/LF** |

---

### Key Engineering Findings and Independent Corrections

1. **Riser Cable Takeoff Correction on Circuit Item C06:**
   - *Independent Audit Finding:* In the initial estimate for C06 OH, cable pulling takeoff code `PULL-MV-L` was calculated as 449.2 LF (`393.2 + 2*8 + 40`), omitting the mandatory 10 ft termination allowance at both equipment terminals ($2 \times 10 = 20\text{ ft}$) and omitting the second riser pole allowance ($40\text{ ft}$).
   - *Correction Applied:* Recomputed per RFP Section 01 11 00 paragraph 3.7:
     $$\text{Circuit-feet} = 1 \times (393.2 + 0 + 2 \times 18 + 2 \times 40) = 509.2\text{ LF}$$
     This updated C06 direct cost to $101,408.49 and total project cost to $143,462.36 ($73.01/LF). Overhead line with underground risers remains by far the most economical permitted conveyance, saving $359,839.20 compared to an all-underground CEDB run ($503,301.56).

2. **Rail Spur Jack-and-Bore Subcontract Price Correction on Item C07:**
   - *Independent Audit Finding:* In sheet `Takeoff`, lines for `C07` (`CEDB`, `UEDB`, `DBC`) subcontract code `SUB-JB` were entered as $28,960.00 due to an addition error on the subcontractor's line items ($6,800 + 11,800 + 10,560 = 29,160$).
   - *Correction Applied:* Corrected `SUB-JB` to $29,160.00 across all C07 jacked alternatives per Subcontract Quote PJB-8817 (pits $6,800 + first conduit $11,800 + 3 additional conduits $10,560).

3. **Effective Surety Bond Rate Recalculation:**
   - Derived the updated effective bond rate of $1.2294\%$ (`bond_rate_pct = 0.01229439`) from the graduated Class B schedule with 3% surcharge applied to the revised total base cost ($1,549,271.74) over all seven recommended designs, and updated all live roll-up formulas.

4. **Technical Sizing and Routing Highlights:**
   - **Mission Feeders (C01 & C02):** Feeder F1 requires 2 parallel sets of 500 kcmil Al to carry 640 A at 100% load factor ($2 \times 360.4\text{ A} = 720.8\text{ A}$). Feeder F2 requires 2 sets of 500 kcmil Al because 350 kcmil provides only $2 \times 279.85\text{ A} = 559.7\text{ A} < 560\text{ A}$ in the high-thermal-resistivity soil near boring B-3 ($\rho = 131\ ^\circ\text{C}\cdot\text{cm/W}$, tabulated as 150). Redundancy rules (IEDS 4.4) are strictly maintained with $> 20\text{ ft}$ separation between Bus A and Bus B routes.
   - **Short-Circuit Governed Sizing (C03, C04, C07):** Available fault current at SWG-C1 is $14.2\text{ kA}$ for $0.5\text{ s}$; 4/0 AWG withstands only $14.1\text{ kA}$ and fails criteria, establishing 250 kcmil ($16.6\text{ kA}$ capability) as the mandatory minimum size for CF-1 (C07) and CF-2 (C04). F3 (C03) requires 350 kcmil Al ($410.1\text{ A} \ge 400\text{ A}$, $23.3\text{ kA}$ short-circuit capability).
   - **Building Distribution (C05):** Ceiling Space Schedule A-501 limits corridor headroom at COR-1D to 14 in and MR-2 to 16 in. Cable tray requires 18 in (6" tray + 12" headroom per IEDS 5.1 / UFC 3-520-01) and is physically excluded. UFGS 26 20 00 3.1.6.7 prohibits EMT for circuits $> 600\text{ V}$. 5" RMC (RGS-5) requires only 6 in, is the sole permitted interior conveyance, clears SCIF IT-1 by $\ge 10\text{ ft}$, and incorporates pull box PB-01 to limit total bends between pull points to $\le 180^\circ$ (below the $270^\circ$ maximum).
   - **Excavation & Tree Protection:** All site excavations maintain $> 1.0\text{ ft/in}$ DBH clearance from all retained survey trees. Trenchless HDD bores cross Mission Drive (70 ft, 48" cover) and Channel DC-1 (140 ft, 120" cover) without open-cutting. Soil Type C near boring B-10 (groundwater at 3.0 ft) utilizes 1.5:1 sloping and dewatering.
   - **Pulling Limits:** Maximum tension is $918.2\text{ lb}$ ($\le 3,000\text{–}6,000\text{ lb}$ allowable); maximum sidewall bearing pressure is $20.8\text{ lb/ft}$ ($\le 600\text{ lb/ft}$ limit per approved submittal SUB-33 71 02-07); conduit fills ($20.9\%\text{ to }31.7\%$) remain below $40\%$.

The study deliverables are completely finished, fully reconciled, verified with automated test suites, and packaged in `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip`.