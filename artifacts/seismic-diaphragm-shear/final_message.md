### Final Task Summary — Delegated Lateral Design of Building B

The delegated seismic lateral design and analysis for **Building B** at the Continental Divide Data Center in Lewis and Clark County, Montana, has been completed, checked, verified for code and project criteria compliance, and archived.

---

### Deliverables and Locations

The completed submission package has been verified and zipped flat (with no enclosing folder) to the designated deliverable location:
`/filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/submission.zip`

The package contains the five required deliverables:

1. **`design_record.json`**
   - **Summary:** Machine-readable design basis, as-built pier schedule (7 South, 6 North, 3 West, 5 East), zone deck attachment assignments (Z1: P5; Z4, Z5, Z8, Z9, Z12: P4; Z2, Z3, Z6, Z7, Z10, Z11: P3), collector lines (C1 chords, C2 drag struts), wall connection marks (JC1, BA2, WA1 @ 6 ft o.c.), resolved conflicts, and reported design quantities across all 12 design load cases (S01–S12).
   - **Status:** Verified consistent with calculations and CAD plan.

2. **`diaphragm_plan.dxf`**
   - **Summary:** Two side-by-side CAD plan views in model units of feet—one for E-W loading and one for N-S loading. Displays distributed diaphragm force $w_{px}$ (1,105 plf for E-W, 947 plf for N-S), deck zone boundaries with assigned patterns and design unit shears, applied shear wall loads $F_x$ on each wall line, chord/drag strut axial forces, roof openings (RO-1, RO-2), grid system (1–9, A–G), revision block, and statement of LRFD design format.
   - **Required Layers Present:** `DIAPHRAGM_SHEAR`, `WALL_FORCE`, `CHORD`, `COLLECTOR`, `DECK_ZONE`, `GRID`, `TITLE`.

3. **`seismic_calculations.xlsx`**
   - **Summary:** Calculation package containing sheets:
     - `WEIGHTS`: Net roof dead load ($784.0\text{ kips}$), Phase 1 RTUs ($45.0\text{ kips}$), perimeter walls tributary to roof ($1,441.5\text{ kips}$), total effective weight $W = 2,270.5\text{ kips}$, $w_{px,X} = 1,446.8\text{ kips}$, $w_{px,Y} = 1,652.7\text{ kips}$.
     - `BASE_SHEAR`: $T_a = 0.244\text{ s}$, $C_s = 0.1375$, base shear $V = 312.2\text{ kips}$.
     - `DIAPHRAGM_FORCES`: Traditional ASCE 7-22 Section 12.10.1 force coefficients, $F_{px}$, spans, and $w_{px}$ for base, future, and erection stages.
     - `WALL_FORCES`: Enveloped wall loads and $A_x$ for all 12 design cases.
     - `PARAPET_ANCHORAGE`: $k_a = 2.0$, $F_p = 755.1\text{ plf}$, parapet transfer $= 316.1\text{ plf}$, Mark WA1 @ $6.0\text{ ft}$ o.c., demand $= 4.53\text{ kips} \le \phi T_n = 7.05\text{ kips}$.
     - `CHORD_FORCES`: Axial demands and design capacities for all 20 chord, collector, and opening framing lines.

4. **`constraint_register.xlsx`**
   - **Summary:** Register of 45 governing requirements (39 hard, 6 soft) citing active project documents and standards (2024 IBC, ASCE 7-22, ACI 318-19, AISI S310, SDC-02, GEO-2026-071, DAP-2, PR-07, ERC-07, OBD-CDDC-B, BDS-2026-DT, RPC-CAT-2026, PROC-114). Contains zero citations to superseded documents, other buildings, or wind load cases.

5. **`design_basis.md`**
   - **Summary:** Engineering design basis narrative covering: Risk Category III and Site Class D seismic basis; intermediate precast shear wall selection; as-built geometry from scan, erection log, and RFI-041; DAP-2 Stage A and B analysis; diaphragm and wall line design forces; wall anchorage and parapet lever action; governing constraint per wall line; installed cost against capital cap; and rejected alternatives.

---

### Key Technical Results

1. **Seismic Basis & System Selection:**
   - **Occupancy & Ground Motion:** Risk Category III ($I_e = 1.25$, county 911 emergency communications tenant per SDC-02 / OBD-CDDC-B); Site Class D ($V_{s,100} = 905\text{ ft/s}$ per GEO-2026-071); $S_{DS} = 0.44$, $S_{D1} = 0.24$, **Seismic Design Category D**.
   - **Lateral System:** **Intermediate Precast Shear Walls** (ASCE 7-22 Table 12.2-1 row A.6). $R = 4.0$, $C_d = 4.0$, $\Omega_0 = 2.0$ ($2.5 - 0.5$ for flexible diaphragm per footnote b). Permitted up to $40\text{ ft}$ height ($h_n = 28\text{ ft} \le 40\text{ ft}$).
   - **Base Shear:** $T_a = 0.244\text{ s}$, $C_s = 0.1375$, $W = 2,270.5\text{ kips}$, $V = 312.2\text{ kips}$.

2. **Diaphragm Design Forces and Capacity Verification:**
   - **Distributed Forces:** $w_{px} = 1,105.2\text{ plf}$ (E-W, span $= 180\text{ ft}$); $w_{px} = 946.9\text{ plf}$ (N-S, span $= 240\text{ ft}$).
   - **Deck Attachment:**
     - High-demand Zone Z1: Pattern **P5** ($36/9$, #12 TEK sidelap @ 9" o.c., $\phi S_n = 1,101\text{ plf}$, $G' = 61.0\text{ kip/in}$). Maximum enveloped demand $= 921.0\text{ plf} \le 1,101\text{ plf}$ ($D/C = 0.837$).
     - Perimeter Zones Z4, Z5, Z8, Z9, Z12: Pattern **P4** ($36/7$, #10 TEK sidelap @ 12" o.c., $\phi S_n = 852\text{ plf}$, $G' = 49.0\text{ kip/in}$). Maximum enveloped demand $= 773.2\text{ plf} \le 852\text{ plf}$ ($D/C = 0.908$).
     - Interior Zones Z2, Z3, Z6, Z7, Z10, Z11: Pattern **P3** ($36/7$, #10 TEK sidelap @ 18" o.c., $\phi S_n = 663\text{ plf}$, $G' = 38.0\text{ kip/in}$). Maximum enveloped demand $= 528.4\text{ plf} \le 663\text{ plf}$ ($D/C = 0.797$).
   - **Deflection & Drift:** Maximum amplified diaphragm deflection $C_d \delta / I_e = 3.79\text{ in} \le 4.0\text{ in}$ limit (OBD-CDDC-B Section 3.1). Storey drift $= 0.12\text{ in} \ll 5.04\text{ in}$ allowable ($0.015 h_{sx}$).

3. **Enveloped Applied Wall Loads:**
   - South Wall: $F_S = 160.3\text{ kips}$ (Case S05 / S09)
   - North Wall: $F_N = 178.0\text{ kips}$ (Case S09 / S02)
   - West Wall: $F_W = 162.8\text{ kips}$ (Case S10 / S06)
   - East Wall: $F_E = 167.8\text{ kips}$ (Case S08 / S03)

4. **Chords, Drag Struts, and Anchorage:**
   - Perimeter Chords & Opening Framing: Member **C1** (L4x4x3/8), max demand $T = 37.9\text{ kips} \le \phi P_n = 92.7\text{ kips}$.
   - Drag Struts across Openings: Member **C2** (L6x4x1/2), max amplified demand ($\Omega_0 = 2.0$) $T_u = 13.2\text{ kips} \le \phi P_n = 153.9\text{ kips}$.
   - Wall Anchorage: $k_a = 2.0$, $F_p = 755.1\text{ plf}$, parapet transfer $= 316.1\text{ plf}$. Anchors: Mark **WA1** (3/4" joist seat anchor) @ $6.0\text{ ft}$ o.c.; demand $= 4.53\text{ kips} \le \phi T_n = 7.05\text{ kips}$.
   - Panel Connections: Mark **JC1** (RPC-24 weld connector), 2 per vertical joint ($\phi V_n = 36.0\text{ kips} > 26.3\text{ kips}$ demand); Mark **BA2** (4-#8 dowels + grouted sleeves, $\phi T_n = 66.0\text{ kips} > 39.0\text{ kips}$ demand on Pier S1).

5. **Cost Verification:**
   - Total Installed Cost: **$386,990.00**
   - Capital Budget Cap: **$395,000.00**
   - Budget Margin: **$8,010.00 under budget** (compliant with PROC-114 Rev 2).

All checks, capacities, and constraints pass with zero exceptions. The task is finished.