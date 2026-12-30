# V2 Engineering Limits, Verification & Qualification Plan (`01_BEST_V2_5x8_PA-CF`)

> **Prototype Status:** All values below are analytical calculations, `cycloidgen` v8.0.0 checks, or digital CAD/STL geometry verifications. **No printed unit has been load-tested on a dynamometer yet.** Do not suspend a live robotic arm from an untested first print without independent gravity protection (power-off spring brake + secondary mechanical catch).

---

## 1. Summary of All 6 Engineering Fixes Implemented in V2

| Senior Review Finding (on V1 `9c46715`) | V1 Status | V2 Resolution (`01_BEST_V2_5x8_PA-CF/`) | Verification Artifact |
|---|---|---|---|
| **Clearance-derated torque only `6.32 N·m`** *(🔴 Critical)* | `6.32 N·m` (`4×10`, `t=24`, `c=0.12/0.15`) | **`17.46 N·m`** (`5×8`, `t=40`, `c=0.05/0.06`, `Cap_id = 22.60 N·m`, `Yield = 80.6 N·m`); even `loose` (`0.07/0.14`) retains **`17.53 N·m`** | [`stage2_8to1/report.json`](01_BEST_V2_5x8_PA-CF/stage2_8to1/report.json) · [`sensitivity.csv`](01_BEST_V2_5x8_PA-CF/inspection/sensitivity.csv) |
| **Custom CNC steel eccentric shafts required** *(🔴 High)* | Lathe-turned `1045` shafts | **100% Zero-CNC default:** stock `Ø8` & `Ø10` hardened linear rods (`100Cr6`) + overhang-free printed PA-CF cam sleeves pinned with `Ø3` DIN 6325 cross-pins inside self-contained ball cam bearings (`6803-2RS` / `6804-2RS`, zero needle brinelling!) + commercial `$3` metal `Ø8→Ø8` rigid coupler on motor shaft | [`stage2_8to1/stl/zero_cnc_cam_sleeve.stl`](01_BEST_V2_5x8_PA-CF/stage2_8to1/stl/zero_cnc_cam_sleeve.stl) · [`interstage_parts/nema23_motor_spacer.stl`](01_BEST_V2_5x8_PA-CF/interstage_parts/nema23_motor_spacer.stl) |
| **Ø8 mm output shaft high torsional stress** *(🟠 High)* | Ø8 mm shaft only (`219 MPa` @ `22 N·m`) | **Option A (Recommended):** Heavy-duty **`Ø84 mm` arm flange** (`4× M6` on `Ø68 BCD`, `6× Ø4×12` steel shear pins on Stage 2's `Ø40 mm` `6808`-supported hub) + NEMA 23 front frame plate (`10.0 mm` bracket gap). **Option B (Drop-In):** NEMA 23 faceplate + hardened `100Cr6`/`4140` Ø8 steel shaft retained as optional drop-in | [`option_a_flange84/`](01_BEST_V2_5x8_PA-CF/interstage_parts/option_a_flange84/) · [`option_b_nema23_dropin/`](01_BEST_V2_5x8_PA-CF/interstage_parts/option_b_nema23_dropin/) |
| **Estimated `9.9 mm` backlash at arm tip** *(🟠 High)* | `9.9 mm` (`61.9′`) | **3 drop-in disc tiers** (same housing & pins) + **`fit/` calibration kit**: Tight (`0.04/0.05`) **`3.81 mm`**, Standard (`0.05/0.06`) **`4.72 mm`**, Loose (`0.07/0.14`) **`7.96 mm`** geometric reversal at 550 mm | [`stl_kinematics.txt`](01_BEST_V2_5x8_PA-CF/inspection/stl_kinematics.txt) · [`fit/`](01_BEST_V2_5x8_PA-CF/fit/) |
| **Unverified "50×" pin-stress reduction claim** *(🟠 High)* | Unverified claim | Removed claim; replaced with **transparent first-order analytical beam & bearing-pressure estimates** below (explicitly marked unverified by FEA or bench test) | Section 3 below |
| **Inter-stage adapter diameter `126 mm`** *(🟡 Medium)* | `126.0 mm` | **Strictly `120.000 mm` OD everywhere** (`Stage 1 Ø104`, `Adapter Ø120.0`, `Stage 2 Ø120.0`, `Frame Plate Ø120.0`) verified across all 2,535+ OCCT solids | [`occt_static.txt`](01_BEST_V2_5x8_PA-CF/inspection/occt_static.txt) |

---

## 2. Independent Digital Verification Results

1. **Exhaustive All-Solids OCCT Interference Check ([`inspection/occt_static.txt`](01_BEST_V2_5x8_PA-CF/inspection/occt_static.txt)):**
   - **`full_40to1_v2_flange84.step` (Option A):** `2,535` valid OCCT solids · `9,274` overlapping bounding-box pairs evaluated with `BRepAlgoAPI_Common` · **`0` interferences (`> 0.001 mm³`)** · Exact Max OD **`120.000 mm`** · Length `254.00 mm` (motor face to arm flange face; `224.00 mm` with optional CNC shaft).
   - **`full_40to1_v2_nema23_8mm.step` (Option B):** `2,537` valid OCCT solids · `9,284` overlapping bounding-box pairs evaluated · **`0` interferences (`> 0.001 mm³`)** · Exact Max OD **`120.000 mm`**.
2. **Direct Exported-STL Kinematic Clearance Verification ([`inspection/stl_kinematics.txt`](01_BEST_V2_5x8_PA-CF/inspection/stl_kinematics.txt)):**
   - Evaluated at `0.5°` input steps over a full output revolution on the actual `Z = 0` STL triangles for BOTH stages across all 3 clearance tiers (`tight`, `standard`, `loose`):
     - `tight`: S1 min ring `0.0365 mm`, out `0.0250 mm` · S2 min ring `0.0375 mm`, out `0.0250 mm` (**PASS**)
     - `standard`: S1 min ring `0.0466 mm`, out `0.0300 mm` · S2 min ring `0.0475 mm`, out `0.0300 mm` (**PASS**)
     - `loose`: S1 min ring `0.0666 mm`, out `0.0700 mm` · S2 min ring `0.0676 mm`, out `0.0700 mm` (**PASS**)
3. **Worst-Case Contact Pressure Sensitivity ([`inspection/sensitivity.csv`](01_BEST_V2_5x8_PA-CF/inspection/sensitivity.csv)):**
   - At `14.5 N·m` running torque (`50/50` sharing with clearance concentration): Stage 1 = **`44.05 MPa`** (`1.02×` to `45 MPa` ref), Stage 2 = **`43.37 MPa`** (`1.04×` to `45 MPa` ref).
   - **Honest sensitivity limits:** Under uneven `75/25` disc sharing with clearance at `14.5 N·m`, peak Hertz stress rises to **`53.1 MPa`** (and **`63.5 MPa`** under `70%` edge loading). At `22.0 N·m` intermittent design load, `50/50` with clearance is **`53.4 MPa`** (well below `PA6-CF` yield-based momentary contact limit `~109 MPa`, but above the `45 MPa` continuous fatigue reference). Print accuracy, conditioning, and equal two-disc contact inspection (marking compound) are therefore mandatory before loaded testing.

---

## 3. Transparent First-Order Analytical Stress Checks (Unverified by FEA or Bench Test)

> All estimates below are **first-order analytical mechanics checks** assuming nominal dimensions and uniform contact across each bearing face. Real FDM anisotropy, print-fit tolerances, and dynamic shock require bench validation.

### A. Stage 2 Output Pin Support: Cantilever vs. Simply-Supported (`output_pin_bridge`)
- Stage 2 output pins: `5× Ø8.0 × 90 mm` hardened `100Cr6` steel dowels on `R = 26.5 mm` (`Ø53 mm` BCD), disc stack `L = 81.0 mm`, socket depth in PA-CF carrier `t_c = 6.0 mm` (`4.0 mm` nominal engagement on standard `90 mm` pin), bridge thickness `4.8 mm` (`3.7 mm` nominal engagement).
- At `22.0 N·m` output torque (assuming 2.5 active pins, `F_pin ≈ 332 N` per loaded pin at mid-span `a ≈ 41 mm`):
  - **Without bridge (cantilevered pin):** Pin reaction moment at carrier socket `M = F × a ≈ 13.6 N·m`. Linear triangular bearing stress in a `5 mm` deep socket `σ_b ≈ 6M / (d × t²) ≈ 408 MPa` (far above PA-CF `65 MPa` compressive yield — sockets would ovalize immediately!), and steel pin tip deflection `δ ≈ F a³ / (3 E I) ≈ 0.18 mm`.
  - **With front support bridge (simply-supported pin, ideally aligned):** Each end carries `~F/2 ≈ 166 N` in direct shear (zero net reaction moment if pin seats flush in both plates). Uniform socket bearing pressure `σ_b ≈ (F/2) / (d × t_eng) ≈ 166 / (8 × 3.7) ≈ 5.6 MPa` (with a `2×` uneven-contact factor: `~11 MPa`, well below `65 MPa`!), and steel pin mid-span deflection `δ ≈ F L³ / (48 E I) ≈ 0.044 mm`.
  - **Practical caveat:** Real print clearance (`0.05 mm`) lets the pin tilt slightly before engaging the bridge; laser-cutting `dxf/output_pin_bridge_laser_5mm.dxf` from **5 mm steel** (`~$2`) eliminates polymer creep in the bridge completely.

### B. Zero-CNC Eccentric Cam Sleeve Cross-Pins (NO Lathe Required)
- **Stage 2 (`8:1`, `Ø10.0 mm` hardened linear rod + `Ø20.0 mm` PA-CF cam sleeves inside `6804-2RS` ball bearings):**
  - Stage 2 input torque at `22.0 N·m` output (`η = 93.4%`): `T_in = 22.0 / (8 × 0.934) = 2.94 N·m`.
  - Cam sleeve min solid wall = `20/2 - 2.7 - 10/2 = 2.3 mm` (max lobe wall `7.7 mm`).
  - Driven by `2× Ø3.0 × 18 mm` hardened DIN 6325 cross-pins (1 per cam) through the `7.7 mm` thick lobe wall: 4 PA-CF bearing faces (`3 mm × 3.5 mm` at mean `R = 7.5 mm`) give first-order bearing yield torque `~20.5 N·m` (`~7×` margin over `2.94 N·m`).
  - Because `6804-2RS` (`20×32×7`, 2 flush per 40 mm disc = 4 total) has its own hardened steel inner race, **no rolling elements touch plastic**.
- **Stage 1 (`5:1`, `Ø8.0 mm` hardened linear rod + `Ø17.0 mm` PA-CF cam sleeves inside `6803-2RS` ball bearings):**
  - Motor torque ≤ `1.26 N·m` (`0.99 N·m` @ `2.2 A` DM542 cap). Coupled to motor via commercial metal `Ø8→Ø8` rigid coupler (zero bare plastic on motor shaft). Cross-pin PA-CF bearing yield torque `~16.7 N·m` (`> 13×` margin).

### C. Output Interface Comparison (Option A vs. Option B)
- **Option A (`output_arm_flange_84mm.stl` — RECOMMENDED):** `6× Ø4.0 × 12 mm` hardened steel radial shear pins at `R = 20.0 mm` locking the `Ø84 mm` flange onto Stage 2's `Ø40 mm` (`6808`-supported, `7.0 mm` wall) boss. First-order PA-CF bearing capacity (`6 × 4 mm × 5 mm × 65 MPa × 0.020 m`) ≈ **`156 N·m`** (`7×` design torque; even with only 2 pins active: `52 N·m`). Arm bolts via `4× M6` on `Ø68 mm` BCD (`48.08 mm` square).
- **Option B (`nema23_output_faceplate.stl` + `Ø8 mm` steel shaft — Drop-In Only):** Solid `Ø8.0 mm` shaft torsional shear stress $\tau = 16T/(\pi d^3)$ is **`144.2 MPa`** @ `14.5 N·m`, **`218.8 MPa`** @ `22.0 N·m`, and **`327.3 MPa`** @ `32.9 N·m` (`2.2 A` stall). **NEVER print the Ø8 shaft in plastic** — requires hardened `100Cr6` / `SUJ2` (`\tau_y \approx 920 MPa`) or quenched & tempered `4140` (`\tau_y \approx 520 MPa`) steel shaft coupled via a commercial steel `Ø8 mm` flanged hub (`4× M4` on `Ø24 BCD`).

---

## 4. Bench Qualification & Gravity Safety Plan (Before Lifting the 5 kg Arm)
1. **Print `fit/` gauges first** (`01..05`) in dry, conditioned PA-CF (`0.6 mm` hardened nozzle, `0.20 mm` layers); tune horizontal expansion / hole compensation before printing the 40 mm discs.
2. **Start with `options/loose/` or default `standard` discs** depending on gauge fit; hand-turn `40` input revolutions in both directions verifying smooth motion, zero binding, and exactly `1` output revolution.
3. **Motor speed-torque check:** At `83.4%` estimated 2-stage efficiency, `14.5 N·m` needs `~0.43 N·m` and `22.0 N·m` needs `~0.66 N·m` at the NEMA 23 shaft (`120–200 RPM`). Verify actual `23HS5628-8.0` + DM542 (`2.2 A` cap) pull-out torque on a guarded bench dynamometer before mounting the arm.
4. **Gravity protection:** Cycloidal drives can back-drive. Install an independent **normally-engaged power-off spring brake** and **secondary mechanical catch** before operating over people or hardware.
