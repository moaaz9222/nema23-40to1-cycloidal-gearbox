# V2.1 Engineering Limits, Verification & Qualification Plan (`01_BEST_V2_5x8_PA-CF`)

> **Prototype Status:** All values below are analytical calculations, `cycloidgen` v8.0.0 checks, or digital CAD/STL geometry verifications. **No printed unit has been load-tested on a dynamometer yet.** Do not suspend a live robotic arm from an untested first print without independent gravity protection (power-off spring brake + secondary mechanical catch).

---

## 1. Summary of All Engineering Fixes Implemented (V1 → V2 → V2.1)

| Review Finding | Earlier Status | V2.1 Resolution (`01_BEST_V2_5x8_PA-CF/`) | Verification Artifact |
|---|---|---|---|
| **Clearance-derated torque & Stage 1 bottleneck** *(🔴 Critical)* | V1 `6.32 N·m`; V2 Stage 1 bottlenecked system to `16.69 N·m` | **True system `Cap_clr = 17.46 N·m` (`+20.4%` above `14.50 N·m` run):** Stage 1 `t = 17 mm` delivers `2.723 N·m` (`20.35 N·m` reflected > Stage 2 `17.46 N·m`; `Cap_id = 22.60 N·m`, **`Yield = 80.6 N·m`** = `3.66×` design load!). Even `options/loose/` (`0.070 mm` rad) retains **`17.53 N·m`** | [`stage1_5to1/report.json`](01_BEST_V2_5x8_PA-CF/stage1_5to1/report.json) · [`stage2_8to1/report.json`](01_BEST_V2_5x8_PA-CF/stage2_8to1/report.json) · [`sensitivity.csv`](01_BEST_V2_5x8_PA-CF/inspection/sensitivity.csv) |
| **Custom CNC shafts & hardened steel drilling** *(🔴 High)* | V1 lathe shafts; V2 required cross-drilling HRC 60+ `100Cr6` rods (and omitted coupler cross-pin bore on S2 rod) | **100% Zero-CNC & 100% Zero-Steel-Drilling:** off-the-shelf **DIN 6885-A pre-keyed shafts** (`Ø8×70 mm` w/ `2×2×32` steel key S1; `Ø10×120 mm` w/ `3×3×80` cam key + `3×3×8` coupler key S2) + identical overhang-free printed PA-CF keyed cam sleeves (flip copy #2 180° around Y for exact 180° phasing!) inside self-contained ball cam bearings (`6803-2RS` / `6804-2RS`) + commercial `$3` metal `Ø8→Ø8` rigid coupler on motor shaft. **ZERO holes drilled in any steel shaft (including Option B)!** | [`stage2_8to1/step/zero_cnc_steel_rod.step`](01_BEST_V2_5x8_PA-CF/stage2_8to1/step/zero_cnc_steel_rod.step) · [`stage2_8to1/step/zero_cnc_cam_key.step`](01_BEST_V2_5x8_PA-CF/stage2_8to1/step/zero_cnc_cam_key.step) · [`stage2_8to1/step/zero_cnc_coupler_key.step`](01_BEST_V2_5x8_PA-CF/stage2_8to1/step/zero_cnc_coupler_key.step) |
| **Tight `0.030 mm` radial output hole clearance** *(🟠 Medium)* | V2 `standard` used `hole_clearance = 0.06` (`0.030 mm` radial) | **Uniform FDM-friendly true radial clearances across all 3 drop-in disc tiers:** `tight` (`0.04/0.08` → **`0.040 mm` rad**, `4.55 mm` tip reversal), **default `standard`** (`0.05/0.10` → **`0.050 mm` rad everywhere**, `5.68 mm` tip reversal), `loose` (`0.07/0.14` → **`0.070 mm` rad everywhere**, `7.96 mm` reversal, `17.53 N·m` Cap_clr) + upgraded [`fit/`](01_BEST_V2_5x8_PA-CF/fit/) gauge bar testing actual DIN 6885 keyway fits | [`stl_kinematics.txt`](01_BEST_V2_5x8_PA-CF/inspection/stl_kinematics.txt) · [`fit/`](01_BEST_V2_5x8_PA-CF/fit/) |
| **Ø8 mm output shaft high torsional stress** *(🟠 High)* | V1 Ø8 mm shaft only (`219 MPa` @ `22 N·m`) | **Option A (Recommended):** Heavy-duty **`Ø84 mm` arm flange** (`4× M6` on `Ø68 BCD`, `6× Ø4×12` steel shear pins on Stage 2's `Ø40 mm` `6808`-supported hub) + NEMA 23 front frame plate (`10.0 mm` bracket gap). **Option B (Drop-In):** NEMA 23 faceplate + drill-free DIN 6885 keyed `Ø8` hardened steel shaft retained as drop-in option | [`option_a_flange84/`](01_BEST_V2_5x8_PA-CF/interstage_parts/option_a_flange84/) · [`option_b_nema23_dropin/`](01_BEST_V2_5x8_PA-CF/interstage_parts/option_b_nema23_dropin/) |
| **Unverified "50×" pin-stress reduction claim** *(🟠 High)* | Unverified claim | Removed claim; replaced with **transparent first-order analytical beam & bearing-pressure estimates** below (explicitly marked unverified by FEA or bench test) | Section 3 below |
| **Inter-stage adapter diameter `126 mm`** *(🟡 Medium)* | `126.0 mm` | **Strictly `120.000 mm` OD everywhere** (`Stage 1 Ø104`, `Adapter Ø120.0`, `Stage 2 Ø120.0`, `Frame Plate Ø120.0`) verified across all 2,640+ OCCT solids | [`occt_static.txt`](01_BEST_V2_5x8_PA-CF/inspection/occt_static.txt) |

---

## 2. Independent Digital Verification Results (V2.1)

1. **Exhaustive All-Solids OCCT Interference Check ([`inspection/occt_static.txt`](01_BEST_V2_5x8_PA-CF/inspection/occt_static.txt)):**
   - **`full_40to1_v2_flange84.step` (Option A):** `2,640` valid OCCT solids (including all DIN 6885 pre-keyed shafts & steel keys) · `9,629` overlapping bounding-box pairs evaluated with `BRepAlgoAPI_Common` · **`0` interferences (`> 0.001 mm³`)** · Exact Max OD **`120.000 mm`** · Length `260.00 mm` (motor face to arm flange face).
   - **`full_40to1_v2_nema23_8mm.step` (Option B):** `2,643` valid OCCT solids (including Option B's keyed `Ø8` shaft & `2×2×7` steel key) · `9,642` overlapping bounding-box pairs evaluated · **`0` interferences (`> 0.001 mm³`)** · Exact Max OD **`120.000 mm`** · Length `290.00 mm`.
2. **Direct Exported-STL Kinematic Clearance Verification ([`inspection/stl_kinematics.txt`](01_BEST_V2_5x8_PA-CF/inspection/stl_kinematics.txt)):**
   - Evaluated at `0.5°` input steps over a full output revolution on the actual `Z = 0` STL triangles for BOTH stages across all 3 uniform radial clearance tiers:
     - `tight` (`0.040 / 0.040 mm` rad): S1 min ring `0.0365 mm`, out `0.0400 mm` · S2 min ring `0.0375 mm`, out `0.0400 mm` (**PASS**)
     - `standard` (`0.050 / 0.050 mm` rad): S1 min ring `0.0466 mm`, out `0.0500 mm` · S2 min ring `0.0475 mm`, out `0.0500 mm` (**PASS**)
     - `loose` (`0.070 / 0.070 mm` rad): S1 min ring `0.0666 mm`, out `0.0700 mm` · S2 min ring `0.0676 mm`, out `0.0700 mm` (**PASS**)
3. **Worst-Case Contact Pressure Sensitivity ([`inspection/sensitivity.csv`](01_BEST_V2_5x8_PA-CF/inspection/sensitivity.csv)):**
   - At `14.5 N·m` running torque (`50/50` sharing with clearance concentration): Stage 1 (`t = 17 mm`) = **`39.97 MPa`** (`1.13×` margin to `45 MPa` ref!), Stage 2 (`t = 40 mm`) = **`43.37 MPa`** (`1.04×` to `45 MPa` ref).
   - **Honest sensitivity limits:** Under uneven `75/25` disc sharing with clearance at `14.5 N·m`, peak Hertz stress rises to `48.95 MPa` (S1) / **`53.11 MPa`** (S2), and `58.51 MPa` (S1) / **`63.48 MPa`** (S2) under `70%` edge loading. At `22.0 N·m` intermittent design load, `50/50` with clearance is `49.23 MPa` (S1) / **`53.42 MPa`** (S2) (well below `PA6-CF` yield-based momentary contact limit `~109 MPa`, but above the `45 MPa` continuous fatigue reference). Print accuracy, conditioning, and equal two-disc contact inspection (marking compound) are therefore mandatory before loaded testing.

---

## 3. Transparent First-Order Analytical Stress Checks (Unverified by FEA or Bench Test)

> All estimates below are **first-order analytical mechanics checks** assuming nominal dimensions and uniform contact across each bearing face. Real FDM anisotropy, print-fit tolerances, and dynamic shock require bench validation.

### A. Stage 2 Output Pin Support: Cantilever vs. Simply-Supported (`output_pin_bridge`)
- Stage 2 output pins: `5× Ø8.0 × 90 mm` hardened `100Cr6` steel dowels on `R = 26.5 mm` (`Ø53 mm` BCD), disc stack `L = 81.0 mm`, socket depth in PA-CF carrier `t_c = 6.0 mm` (`4.0 mm` nominal engagement on standard `90 mm` pin), bridge thickness `4.8 mm` (`3.7 mm` nominal engagement).
- At `22.0 N·m` output torque (assuming 2.5 active pins, `F_pin ≈ 332 N` per loaded pin at mid-span `a ≈ 41 mm`):
  - **Without bridge (cantilevered pin):** Pin reaction moment at carrier socket `M = F × a ≈ 13.6 N·m`. Linear triangular bearing stress in a `5 mm` deep socket `σ_b ≈ 6M / (d × t²) ≈ 408 MPa` (far above PA-CF `65 MPa` compressive yield — sockets would ovalize immediately!), and steel pin tip deflection `δ ≈ F a³ / (3 E I) ≈ 0.18 mm`.
  - **With front support bridge (simply-supported pin, ideally aligned):** Each end carries `~F/2 ≈ 166 N` in direct shear (zero net reaction moment if pin seats flush in both plates). Uniform socket bearing pressure `σ_b ≈ (F/2) / (d × t_eng) ≈ 166 / (8 × 3.7) ≈ 5.6 MPa` (with a `2×` uneven-contact factor: `~11 MPa`, well below `65 MPa`!), and steel pin mid-span deflection `δ ≈ F L³ / (48 E I) ≈ 0.044 mm`.
  - **Practical caveat:** Real print clearance (`0.05 mm`) lets the pin tilt slightly before engaging the bridge; laser-cutting `dxf/output_pin_bridge_laser_5mm.dxf` from **5 mm steel** (`~$2`) eliminates polymer creep in the bridge completely.

### B. Zero-CNC & Zero-Steel-Drilling DIN 6885 Keyed Eccentric Cam Cartridges
- **Stage 2 (`8:1`, commercial `Ø10 × 120 mm` DIN 6885 pre-keyed shaft + `3×3×80 mm` cam key + `3×3×8 mm` coupler key):**
  - Stage 2 input torque at `22.0 N·m` output (`η = 93.4%`): `T_in = 22.0 / (8 × 0.934) = 2.94 N·m` (`1.94 N·m` @ `14.5 N·m` run).
  - Keyway is placed at `+Y` (`90°` perpendicular to the `±X` eccentricity), leaving **`2.59 mm` minimum solid PA-CF wall** at the worst keyway corner (`3.25 mm` centerline wall) enclosed directly inside the hardened steel `6804-2RS` inner races! Flipping copy #2 of `zero_cnc_cam_sleeve.stl` upside-down (`180°` around Y) gives exact `180°` phase on the **same `3×3×80 mm` key**.
  - Cam key PA-CF bearing capacity (`1.2 mm` hub engagement × `40 mm` × 2 cams × `65 MPa` × `R_mean 5.6 mm`) ≈ **`35.0 N·m`** (**`11.9×` design torque**!). Steel key shear stress = `2.45 MPa`.
  - Inter-stage coupler key (`3×3×8 mm` at `120°`, `90°` away from split slot & M4 set-screw): key bearing capacity alone ≈ **`3.50 N·m`** (`1.8×` run, `1.2×` design) + tangential `M4` split-clamp friction adds `~3.5 N·m` → **`~7.0 N·m` combined (`2.4×` design torque)** with **ZERO steel drilling**!
- **Stage 1 (`5:1`, commercial `Ø8 × 70 mm` DIN 6885 pre-keyed shaft + `2×2×32 mm` steel key):**
  - Motor torque ≤ `1.26 N·m` (`0.99 N·m` @ `2.2 A` DM542 cap). Coupled to motor via commercial metal `Ø8→Ø8` rigid coupler (zero bare plastic on motor shaft).
  - Keyway at `+Y` leaves **`2.61 mm` minimum solid PA-CF wall** at the worst keyway corner (`3.08 mm` centerline wall). Cam key PA-CF bearing capacity (`0.8 mm` × `17 mm` × 2 cams × `65 MPa` × `R_mean 4.4 mm`) ≈ **`7.78 N·m`** (**`7.9×` at `2.2 A` fuse**, **`6.2×` full motor stall**!).

### C. Output Interface Comparison (Option A vs. Option B)
- **Option A (`output_arm_flange_84mm.stl` — RECOMMENDED):** `6× Ø4.0 × 12 mm` hardened steel radial shear pins at `R = 20.0 mm` locking the `Ø84 mm` flange onto Stage 2's `Ø40 mm` (`6808`-supported, `7.0 mm` wall) boss. First-order PA-CF bearing capacity (`6 × 4 mm × 5 mm × 65 MPa × 0.020 m`) ≈ **`156 N·m`** (`7×` design torque; even with only 2 pins active: `52 N·m`). Arm bolts via `4× M6` on `Ø68 mm` BCD (`48.08 mm` square).
- **Option B (`nema23_output_faceplate.stl` + keyed `Ø8 mm` steel shaft — Drop-In Only):** Solid `Ø8.0 mm` shaft torsional shear stress $\tau = 16T/(\pi d^3)$ is **`144.2 MPa`** @ `14.5 N·m`, **`218.8 MPa`** @ `22.0 N·m`, and **`327.3 MPa`** @ `32.9 N·m` (`2.2 A` stall). **NEVER print the Ø8 shaft in plastic** — requires hardened `100Cr6` / `4140` pre-keyed `Ø8` steel shaft (`2×2×7 mm` DIN 6885 key + commercial steel `Ø8 mm` flanged hub on `4× M4` `Ø24 BCD`).

---

## 4. Bench Qualification & Gravity Safety Plan (Before Lifting the 5 kg Arm)
1. **Print `fit/` gauges first** (`01..05`) in dry, conditioned PA-CF (`0.6 mm` hardened nozzle, `0.20 mm` layers); verify bearings AND actual DIN 6885 keyed shafts (`Ø10 + 3×3 key`, `Ø8 + 2×2 key`) on `03_bearing_pin_tolerance_bar.stl`, adjusting slicer *XY Hole Compensation* before printing the 40 mm discs.
2. **Start with default `standard` (`0.050 mm` rad) or `options/loose/` (`0.070 mm` rad) discs** depending on gauge fit; hand-turn `40` input revolutions in both directions verifying smooth motion, zero binding, and exactly `1` output revolution.
3. **Motor speed-torque check:** At `83.4%` estimated 2-stage efficiency, `14.5 N·m` needs `~0.43 N·m` and `22.0 N·m` needs `~0.66 N·m` at the NEMA 23 shaft (`120–200 RPM`). Verify actual `23HS5628-8.0` + DM542 (`2.2 A` cap) pull-out torque on a guarded bench dynamometer before mounting the arm.
4. **Gravity protection:** Cycloidal drives can back-drive. Install an independent **normally-engaged power-off spring brake** and **secondary mechanical catch** before operating over people or hardware.
