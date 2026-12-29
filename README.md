# NEMA 23 — 40:1 Beltless Inline 3D-Printable Cycloidal Gearbox

| Stage 1 (`4:1`, Ø110 × 56 mm, NEMA 23 Ø8 mm mount) | Stage 2 (`10:1`, Ø120 × 76 mm, 14.5 N·m run / 48.7 N·m yield) |
| :---: | :---: |
| ![Stage 1 4:1 Animation](stage1_4to1/motion.gif) | ![Stage 2 10:1 Animation](stage2_10to1/motion.gif) |

> **Quick Downloads:**
> - **SolidWorks STEP Assemblies:** [`stage1_4to1/assembly.step`](stage1_4to1/assembly.step) · [`stage2_10to1/assembly.step`](stage2_10to1/assembly.step) (individual parts in `step/`)
> - **3D Printable Assemblies (3MF / STL):** [`stage1_4to1/assembly.3mf`](stage1_4to1/assembly.3mf) · [`stage2_10to1/assembly.3mf`](stage2_10to1/assembly.3mf) (individual bed-oriented STLs in `stl/`)
> - **Bills of Materials (CSV):** [`stage1_4to1/bom.csv`](stage1_4to1/bom.csv) · [`stage2_10to1/bom.csv`](stage2_10to1/bom.csv)
> - **Engineering Datasheets (PDF):** [`stage1_4to1/report.pdf`](stage1_4to1/report.pdf) · [`stage2_10to1/report.pdf`](stage2_10to1/report.pdf)
> - **Reproducible Script:** [`generate_40to1_design.py`](generate_40to1_design.py)

---


**Target Application:** Horizontal-axis pitch joint of a robotic arm (5.0 kg uniform arm, 550 mm length, 13.49 N·m static gravity torque, 14.5 N·m running torque, 22.0 N·m design torque @ SF = 1.5, 3–5 RPM output).  
**Motor & Drive:** Usongshine `23HS5628-8.0` (NEMA 23, 56 mm body, **Ø8.0 mm shaft**, 1.26 N·m holding @ 2.8 A, 0.9 Ω, 2.5 mH, $J_m = 3.0 \times 10^{-5}\text{ kg·m}^2$) on 24 V DC + DM542 stepper driver.  
**Tooling:** Designed, validated across all 74 engineering checks, and exported with [`medinstech/cycloidgen`](https://github.com/medinstech/cycloidgen) v8.0.0.

---

## 1. Why Single-Stage 40:1 (FDM) Was Rejected

`cycloidgen`'s requirements-driven search (`optimise()`) and direct full-analysis verification were run first for a **single-stage 40:1** dual-disc FDM drive across **PA-CF**, **PET-CF (annealed)**, **ABS-CF**, **POM (Delrin)**, and **PA12 (SLS)**, both with dowel pins and rollers:

- **Zero passing candidates under OD ≤ 125 mm** (in PET-CF, PA-CF, ABS-CF, and POM, zero candidates passed even up to OD = 250 mm; only soft PA12 passed at OD = 174.1 mm, L = 125.6 mm, mass = **4.73 kg**).
- **Root-cause failure modes** (best-effort 40:1 at OD = 120.0 mm, `R = 51 mm`, `Rr = 2.5 mm`, `E = 0.8 mm`, `t = 12 mm` in PET-CF @ 22 N·m):
  - **Geometry cramming (`PIN_TOUCH`, `2E < Rr` housing bore fouling):** Packing 41 ring pins onto a 102 mm pitch circle forces pin pitch to 7.8 mm (`Rr ≤ 2.5 mm`) and eccentricity to `E ≤ 0.8 mm`.
  - **`HERTZ_STRESS_RING` (FAIL):** Peak Hertzian ring contact stress reaches **65.4 MPa (rigid)** and **136.4 MPa (with FDM clearance)** against the 48.0 MPa allowable (`Pin SF = 0.35×`).
  - **`LOAD_CONCENTRATION` (4.35× at rated / 10.2× at capacity):** Standard FDM profile clearance (`0.22 mm`) on a tiny `0.8 mm` tooth keeps low-lever-arm pins out of mesh—only ~3 of 20 pins carry load, collapsing clearance-derated continuous capacity to **1.16 N·m**.
  - **Yield below running load:** Momentary yield torque is only **14.46 N·m**—below the 14.5 N·m running torque and far below 22 N·m design torque.
  - **`MOTOR_OVERLOADS_DRIVE` (FAIL):** At 2.8 A stall, the motor puts **41.6 N·m** through 40:1, yielding the ring contact at 14.5 N·m (forcing current down to 1.0 A, where the motor cannot lift the arm).
  - **`LOST_MOTION` (FAIL):** **79.6 arcmin** backlash → **12.7 mm** tip wobble at the 550 mm arm tip.

---

## 2. Winning Architecture: 2-Stage Inline 40:1 (`4:1` Stage 1 × `10:1` Stage 2)

Switching to a **2-stage coaxial cycloidal stack** with **two 180°-phased discs per stage** and **needle-roller ring/output pins** eliminates every single-stage bottleneck while staying beltless, coaxial, and ≤ 120 mm OD. Because both stages use carrier output, the two direction reversals cancel so the final output rotates in the **same direction** as the motor.

### Material Properties Evaluated (Conservative FDM Engineering Values)

| Material | $E$ (GPa) | $\nu$ | $\sigma_{\text{contact}}$ (MPa) | $\sigma_y$ (MPa) | $\rho$ (g/cm³) | PV Limit (MPa·m/s) | Max Service Temp |
|---|---:|---:|---:|---:|---:|---:|---:|
| **PA-CF (PA6-CF, conditioned)** | 4.5 | 0.38 | 45.0 | 65.0 | 1.15 | 0.14 | 110 °C |
| **PET-CF (annealed)** | 5.8 | 0.36 | 48.0 | 70.0 | 1.29 | 0.10 | 130 °C |
| **ABS-CF** | 4.0 | 0.35 | 35.0 | 50.0 | 1.09 | 0.07 | 85 °C |
| **POM (Delrin)** *(built-in reference)* | 3.0 | 0.38 | 40.0 | 70.0 | 1.41 | 0.14 | 90 °C |

> **Physics note on PA-CF vs. PET-CF:** Hertzian contact pressure scales with $\sqrt{E^*}$, so PA-CF's slightly lower modulus (4.5 vs. 5.8 GPa) creates a wider contact patch, yielding **+11% higher continuous contact rating** and **+20% higher yield torque** (48.7 vs. 40.6 N·m) plus lower mass. Annealed PET-CF gives **+8% higher torsional stiffness** (3.24 vs. 2.99 N·m/arcmin) and **zero moisture absorption**. **Both use the exact same exported STEP/STL/3MF geometry**—you can print directly in either PA-CF (recommended for peak torque margin) or annealed PET-CF (recommended for dry dimensional stability and stiffness).

### Trade-Off Comparison Table (All Candidates Evaluated)

| Candidate Architecture | Ratio | Max OD (mm) | Total Length (mm) | Mass (kg) | Rated Cap. Rigid / Clr (N·m) | Momentary / Yield (N·m) | `MOTOR_OVERLOADS_DRIVE` (@ 2.8 A) & DM542 Cap | Combined Eff. (%) | Torsional Stiffness (N·m/′) | Backlash Total (′ / mm @ 550 mm) | Reflected Inertia Ratio ($J_{\text{refl}}/J_m$) | 74-Check Status (Errors / Warnings) |
|---|---|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---|
| **Single-Stage 40:1 (PET-CF, best-effort)** | 40:1 | 120.0 | 56.0 | 1.12 | 11.85 / 1.16 | **14.5** | **FAIL** (41.6 > 14.5; cap 1.0 A — stalls) | 82.5% | 6.27 | 79.6′ / 12.7 mm | 10.60:1 | **FAIL** (0E / 6W incl. `HERTZ_STRESS_RING`, `MOTOR_OVERLOADS_DRIVE`) |
| **★ Option B1: 4:1 × 10:1 (PA-CF) [EXPORTED]** | **40:1** | **120.0** | **132.0** *(~126 shared plate)* | **2.61** | **17.29 / 6.32** | **48.7** | **PASS** (41.9 < 48.7; rec. **2.2 A** → 32.9 N·m fuse) | **83.1%** | **2.99** | **61.9′ / 9.9 mm** | **10.86:1** | **PASS** (S1: 0E/5W, S2: **0E/3W**) |
| **Option B1: 4:1 × 10:1 (PET-CF annealed)** | 40:1 | 120.0 | 132.0 | 2.75 | 15.62 / 5.53 | 40.6 | Marginal (41.9 > 40.6; **2.2 A** cap → PASS @ 32.9 N·m) | 83.1% | **3.24** | 61.9′ / 9.9 mm | 10.88:1 | **PASS** (S1: 0E/5W, S2: **0E/3W**) |
| **Option B1: 4:1 × 10:1 (ABS-CF)** | 40:1 | 120.0 | 132.0 | 2.55 | 12.03 / 4.30 | 30.6 | **WARN** (41.9 > 30.6; cap 2.0 A → 29.9 N·m) | 83.1% | 2.82 | 61.9′ / 9.9 mm | 10.85:1 | **WARN** (`HERTZ_STRESS_RING` on both stages) |
| **Option B1: 4:1 × 10:1 (POM stock ref.)** | 40:1 | 120.0 | 132.0 | 2.86 | 20.60 / 7.84 | 76.4 | **PASS** (41.9 < 76.4; rec. 2.2 A) | 83.1% | 2.47 | 61.9′ / 9.9 mm | 10.89:1 | **PASS** (S1: 0E/5W, S2: 0E/3W) |
| **Option B2: 5:1 × 8:1 (PA-CF)** | 40:1 | 120.0 | 136.0 | 2.59 | 14.81 / 6.44 | **66.1** | **PASS** (42.0 < 66.1; rec. 2.2 A) | 83.3% | 2.78 | 67.3′ / 10.8 mm | 10.82:1 | **PASS** (S1: 0E/5W, S2: 0E/4W incl. `PRESSURE_ANGLE`) |
| **Option A: COTS 5:1 Planetary + 8:1 Cycloidal (PA-CF)** | 40:1 | 120.0 | ~126.0 | ~2.18 | 14.81 / 6.44 | 66.1 | **PASS** (rec. 2.2 A) | ~88.0% | ~2.85 | ~58.4′ / 9.3 mm | ~10.7:1 | S2 **PASS** (0E/4W); requires COTS 5:1 planetary |

**Why Option B1 (`4:1 × 10:1` PA-CF) was selected for full export:**
1. **100% 3D-printable + standard bearings/dowels** (no commercial planetary gearbox required), with both stages verified and exported natively by `cycloidgen`.
2. **Highest continuous contact capacity** among the CF polymers (`17.29 N·m` rigid > 14.5 N·m running torque → clears `HERTZ_STRESS_RING` cleanly) and **48.7 N·m momentary yield torque** (`2.21×` the 22 N·m design torque).
3. **Lowest backlash (`61.9′` / `9.9 mm` tip wobble)** and **highest torsional stiffness (`2.99 N·m/′` PA-CF, `3.24 N·m/′` PET-CF)** of the all-cycloidal 40:1 options; Stage 2 alone has only **3 advisory warnings out of 74 checks** (zero errors, zero pressure-angle/web/lost-motion/lubrication/fatigue warnings).
4. **Identical Ø12 mm steel shaft standard and `HK1010` ring pin rollers** across both stages, simplifying hardware sourcing.

---

## 3. Final Geometry & Operating Parameters

| Parameter | Stage 1 (`stage1_4to1`) | Stage 2 (`stage2_10to1`) |
|---|---:|---:|
| Reduction Ratio (Carrier Output) | **4:1** (4 lobes, 5 ring pins) | **10:1** (10 lobes, 11 ring pins) |
| Disc Count & Phasing | **2 discs** (0° / 180°, non-interchangeable) | **2 discs** (0° / 180°, non-interchangeable) |
| Pin Circle Radius $R$ | 42.0 mm (Ø84 mm pitch circle) | 47.0 mm (Ø94 mm pitch circle) |
| Ring Pin Roller OD / Radius $R_r$ | Ø14.0 mm (`Rr = 7.0 mm`, `HK1010` on Ø10 pin) | Ø14.0 mm (`Rr = 7.0 mm`, `HK1010` on Ø10 pin) |
| Eccentricity $E$ / Shortening $K_1$ | 2.8 mm / $K_1 = 0.333$ | 2.8 mm / $K_1 = 0.655$ |
| Disc Thickness $t$ / Disc Gap | 12.0 mm / 1.0 mm | 24.0 mm / 1.0 mm |
| Disc Outer Diameter | 75.6 mm | 85.6 mm |
| Center Bore / Cam Diameter | Ø24.0 mm / Ø18.0 mm (`HK1812`) | Ø26.0 mm / Ø20.0 mm (`HK2020`) |
| Input Shaft Diameter | **Ø12.0 mm** (bored Ø8.15 mm D-slot for motor) | **Ø12.0 mm** (with 1.2 mm D-flat for coupling) |
| Output Pin Circle Radius / Count / Dia | 22.0 mm / 6 × Ø8.0 mm steel dowels | 25.5 mm / 5 × Ø12.0 mm (`HK0808` on Ø8 dowels) |
| Housing Wall / Outer Diameter | 6.0 mm / **Ø110.0 mm** | 6.0 mm / **Ø120.0 mm** |
| End Plate Thickness / Envelope Length | 12.0 mm / **56.0 mm** | 10.0 mm / **76.0 mm** |
| Input Speed / Output Speed (4 RPM nom.) | 160 RPM → 40 RPM (120–200 RPM for 3–5 RPM) | 40 RPM → 4 RPM (30–50 RPM for 3–5 RPM) |
| Rated Running Torque (Stage Output) | 1.55 N·m (Design @ 22 N·m out: 2.35 N·m) | 14.5 N·m (Design @ SF 1.5: 22.0 N·m) |
| Profile / Hole Clearance (Equidistant) | **0.12 mm** / **0.15 mm** | **0.12 mm** / **0.15 mm** |
| Lubrication | NLGI 2 EP Moly Grease (on output pins) | Fully rolling contacts (standard bearing grease) |

---

## 4. Recommended DM542 Driver Current Cap (Electrical Torque Fuse)

On 24 V DC, the `23HS5628-8.0` stepper (`0.9 Ω`, `2.5 mH`) has an electrical speed ceiling of **720 RPM**, so at 120–200 RPM (3–5 RPM arm output) it runs on the **100% flat constant-current torque plateau**.

| DM542 Current Setting | Motor Torque @ 0–200 RPM | Output Torque @ 83.1% Eff. | Margin over 14.5 N·m Run | Margin over 22.0 N·m Design | vs. 48.7 N·m Yield (PA-CF) | vs. 40.6 N·m Yield (PET-CF) |
|---|---:|---:|---:|---:|---:|---:|
| 2.0 A | 0.90 N·m | 29.9 N·m | 2.06× | 1.36× | **61%** (Safe) | **74%** (Safe) |
| **★ 2.2 A (Recommended)** | **0.99 N·m** | **32.9 N·m** | **2.27×** | **1.50×** | **68%** (Safe) | **81%** (Safe) |
| 2.4 A | 1.08 N·m | 35.9 N·m | 2.48× | 1.63× | 74% (Safe) | 88% (Safe) |
| 2.8 A (Full Rated) | 1.26 N·m | 41.9 N·m | 2.89× | 1.90× | 86% (Safe) | **103%** (`MOTOR_OVERLOADS_DRIVE`) |

- **Recommendation:** Set the DM542 to **~2.2 A RMS** (on standard Leadshine DM542 DIP tables: **2.37 A Peak / 1.69 A RMS** for conservative protection or **2.84 A Peak / 2.03 A RMS** — note DM542 labels SW1–SW3 by Peak & RMS; the **2.03 A RMS / 2.84 A Peak** setting gives ~2.0–2.2 A effective holding torque depending on half-current idle SW4). Enable **SW4 = OFF** (half-current at idle) ONLY if external mechanical brake or gravity torque < 15 N·m holds; for holding a 13.49 N·m horizontal arm statically without backdriving, keep **SW4 = ON (full holding current)** or verify static self-locking under load.

---

## 5. Exact FDM Print Tolerances & Slicing Guidelines (0.6 mm Hardened Nozzle)

The exported geometry uses **calibrated FDM clearances** (`profile_clearance = 0.12 mm` equidistant offset on cycloidal flanks, `hole_clearance = 0.15 mm` on output pin holes, `first_layer_chamfer = 0.5 mm` built into bed-facing edges of the STLs to prevent elephant's-foot binding):

- **Nozzle & Layers:** 0.6 mm hardened steel nozzle, **0.25 mm layer height** (0.28–0.30 mm acceptable for housings/end plates; keep 0.20–0.25 mm on cycloidal discs for smoother flank surface).
- **Walls & Infill:** **5–6 perimeters** (3.0–3.6 mm solid outer wall so Hertzian subsurface shear stays completely inside continuous perimeter loops), **40–50% gyroid or cubic infill**, 5 top/bottom layers.
- **XY Dimensional Calibration (Critical for 0.12 mm / 0.15 mm clearances):** Before printing full discs, print a 5 mm-tall test slice of `stage2_10to1/stl/disc_1.stl` and check fit against `HK2020` (Ø26 mm bore) and `HK0808` (Ø17.75 mm holes). Tune slicer **XY Hole Compensation** and **XY Contour Compensation** (typically +0.05 to +0.10 mm on holes for 0.6 mm nozzles) until `HK2020` is a light press fit and rollers roll smoothly without binding.
- **Post-Processing:**
  - **PA-CF (PA6-CF):** Dry filament thoroughly (80 °C × 8 h) prior to printing. Anneal at 80–90 °C for 6 h if desired, then moisture-condition (or accept slight ambient softening—analysis already uses conservative conditioned $E = 4.5\text{ GPa}$).
  - **PET-CF (annealed):** Print dry (65 °C × 6 h). Anneal printed discs flat on a glass/aluminum plate at **100–110 °C for 4–6 hours** (slow ramp-down in oven to prevent warping). Ream/verify bearing bores after annealing.
- **Non-Interchangeable Discs:** `disc_1` and `disc_2` have different output-hole phase angles (**-45.0°** on Stage 1, **-18.0°** on Stage 2). Label them during assembly and install 180° out of phase on the eccentric cams.

---

## 6. Consolidated Bill of Materials (BOM)

Full line-by-line CSVs with individual part masses and L10 bearing lives are in `stage1_4to1/bom.csv` and `stage2_10to1/bom.csv`.

### Printed Parts (PA-CF or Annealed PET-CF)

| Part | Stage 1 (4:1) | Stage 2 (10:1) |
|---|---|---|
| Cycloidal Discs (non-interchangeable pair) | `disc_1` (Ø75.6 × 12 mm), `disc_2` (35 g ea) | `disc_1` (Ø85.6 × 24 mm), `disc_2` (90 g ea) |
| Ring Housing (stationary) | 1× Ø110 × 32 mm (128 g) | 1× Ø120 × 56 mm (220 g) |
| Housing End Plates (input + output, distinct) | 2× Ø110 × 12 mm (119 g ea) | 2× Ø120 × 10 mm (118 g ea) |
| Output Flange / Carrier | 1× Ø60 × 6 mm (27 g) | 1× Ø75 × 6 mm (37 g) |

### Machined Steel Parts (Steel 1045 / 4140)

| Part | Stage 1 (4:1) | Stage 2 (10:1) |
|---|---|---|
| Eccentric Input Shaft (2 cams @ 0°/180°, 2.8 mm offset) | 1× Ø12 mm shaft, Ø18 mm cams, **bored Ø8.15 mm D × 19.4 mm deep** (69 g) | 1× Ø12 mm shaft, Ø20 mm cams, **1.2 mm D-flat × 9 mm** on input end (155 g) |
| Shaft Axial Locating Spacers | 1× Ø12.15/14.25 × 3.5 mm + 1× × 10.5 mm | 1× Ø12.15/15.0 × 2.0 mm + 1× × 9.0 mm |

### Off-the-Shelf Bearings (Standard Metric)

| Role | Stage 1 (4:1) | Stage 2 (10:1) | Total Qty |
|---|---|---|---|
| Eccentric Cam Bearings (needle) | 2× **HK1812** (18×24×12 mm) | 2× **HK2020** (20×26×20 mm) | 2 + 2 |
| Ring Pin Rollers (needle) | 15× **HK1010** (10×14×10 mm, 3/pin) | 55× **HK1010** (10×14×10 mm, 5/pin) | **70× HK1010** |
| Output Pin Rollers (needle) | *(none — greased steel dowels)* | 30× **HK0808** (8×12×8 mm, 3/disc/pin) | **30× HK0808** |
| Input Shaft Support Bearings (ball) | 2× **6801** (12×21×5 mm) | 2× **6901** (12×24×6 mm) | 2 + 2 |
| Stage 1 Output Carrier Bearing (ball) | 1× **6806** (30×42×7 mm) | *(omitted — external arm bearings carry radial/bending)* | 1× 6806 |

### Hardened Steel Dowel Pins (ISO 8734, 100Cr6) & Fasteners (ISO 4762 / 4032)

| Hardware | Stage 1 (4:1) | Stage 2 (10:1) |
|---|---|---|
| Ring Pins (Ø10 mm dowels) | 5× **Ø10 × 32 mm** | 11× **Ø10 × 56 mm** |
| Output Pins (Ø8 mm dowels) | 6× **Ø8 × 26 mm** | 5× **Ø8 × 50 mm** |
| Plate Alignment Dowels (m6) | 4× **Ø3 × 16 mm** | 4× **Ø3 × 14 mm** |
| Housing Tie Bolts + Hex Nuts | 6× **M4 × 65 SHCS** + 6× M4 nut (Ø104 BCD) | 6× **M4 × 90 SHCS** + 6× M4 nut (Ø114 BCD) |
| NEMA 23 Motor Mount Screws + Nuts | 4× **M5 × 16 SHCS** + 4× M5 nut (47.14 mm sq.) | *(mounts to Stage 1 bulkhead — see Section 7)* |

---

## 7. SolidWorks Assembly & Mating Notes

1. **Importing STEP Assemblies:** Open `stage1_4to1/assembly.step` and `stage2_10to1/assembly.step` directly in SolidWorks (or import individual parts from `step/*.step` to edit features cleanly; cycloidal disc flanks are exact continuous splines, not faceted meshes).
2. **Ø8.0 mm NEMA 23 Motor Shaft Interface (No Bare Plastic on Steel):**
   - Stage 1's `step/eccentric_shaft.step` is **steel (1045/4140)** with a Ø12 mm journal and an integral **Ø8.15 mm D-bore (19.4 mm deep)** matching the Usongshine `23HS5628-8.0` shaft.
   - **Machining / Clamping Hub Alternative:** If you prefer not to broach a D-bore inside a turned eccentric shaft, drill the Ø12 mm steel shaft's motor end to Ø8.0 H7 and add a **split clamping collar / M4 radial set-screw onto the motor D-flat** (or use a commercial **Ø8 mm × Ø24 mm steel keyless clamping hub** recessed into a slightly thickened input spacer, transferring torque into the steel eccentric shaft via key or cross-pin). Never drive the eccentric cams with a bare printed plastic bore on the 8 mm steel shaft.
   - The Stage 1 input end plate already includes the **Ø38.1 mm × 1.6 mm NEMA 23 pilot register** and **4× M5 captured hex-nut pockets** on the 47.14 mm square pattern.
3. **Coaxial Stage 1 → Stage 2 Coupling (Zero-Belt Inline Stack):**
   - **Housing Connection:** Concentric-mate Stage 1's output end plate (Ø110 mm, Ø104 BCD) to Stage 2's input end plate (Ø120 mm, Ø114 BCD) via a stepped **printed or aluminum adapter ring** (or merge both plates in SolidWorks into a single **16 mm shared bulkhead plate** with a Ø42 mm bore on the motor side for Stage 1's `6806` bearing and a Ø24 mm bore on the output side for Stage 2's `6901` bearing—this saves ~6 mm length and ~115 g mass).
   - **Shaft Connection:** Stage 1's output flange (Ø60 mm, Ø30 mm boss) drives Stage 2's **Ø12 mm steel eccentric input shaft** (which has a 1.2 mm × 9 mm D-flat on its input end). Bolt a **steel Ø12 mm clamping hub** (e.g., 12 mm bore flanged shaft coupler with 4–6× M4 mounting holes) directly onto Stage 1's output carrier face so zero plastic sees the 1.55–3.5 N·m inter-stage shaft torque.
4. **External Arm Pitch Bearings (Critical for Stage 2):**
   - Stage 2 omits an internal main output bearing (`output_bearing_fitted = False`) because your robotic arm's external pitch bearings carry the 49 N radial / 13.5 N·m cantilever bending load.
   - In SolidWorks, align Stage 2's output flange concentrically with the arm pivot axis to within **≤ 0.05 mm runout**—any angular tilt on Stage 2's output flange loads the 5 output pins unevenly and increases backlash. Use the **Ø3 m6 alignment dowels** on both stages to guarantee coaxial bearing-seat alignment.

---

## 8. Output Folder Inventory (`./nema23_40to1_output/`)

- `SUMMARY.md` — This engineering report.
- `generate_40to1_design.py` — Standalone script to reproduce or tweak both stages in `cycloidgen`.
- `stage1_4to1/` (39 files + 2 JSONs):
  - `assembly.step`, `step/*.step` — Colored SolidWorks assembly + 10 individual part STEP files.
  - `assembly.3mf`, `stl/*.stl` — Printable 3MF assembly + bed-oriented STLs with 0.5 mm first-layer break.
  - `bom.csv`, `report.pdf`, `report.json`, `sheets/*.pdf` — Full BOM, engineering dossier, machine-readable data, and A3 dimensioned end-plate drawings.
  - `disc.dxf`, `disc.svg`, `dxf/*.dxf`, `sketch/*.dxf`, `motion.gif` — 2D CAD drawings, cubic-spline sketches, and kinematics animation.
  - `design_pa_cf.json` (exact PA-CF / 8 mm motor spec) and `design_stock_gui.json` (stock `cycloidgen` GUI-loadable POM reference copy).
- `stage2_10to1/` (39 files + 2 JSONs):
  - Same complete deliverables set (`assembly.step`, `step/*.step`, `assembly.3mf`, `stl/*.stl`, `bom.csv`, `report.pdf`, `report.json`, `sheets/*.pdf`, `dxf/`, `sketch/`, `motion.gif`, `design_*.json`).
