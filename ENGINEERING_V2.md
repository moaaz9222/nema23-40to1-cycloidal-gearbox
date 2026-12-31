# V2.2 Engineering Limits, Verification & Qualification Plan (`01_BEST_V2_5x8_PA-CF`)

> **Prototype Status:** All values below are analytical calculations, `cycloidgen` v8.0.0 checks, or digital CAD/STL geometry verifications. **No printed unit has been load-tested on a dynamometer yet.** Do not suspend a live robotic arm from an untested first print without independent gravity protection (power-off spring brake + secondary mechanical catch).

---

## 1. Summary of All Engineering Fixes Implemented (V1 → V2 → V2.1 → V2.2)

| Review Finding | Earlier Status | V2.2 Resolution (`01_BEST_V2_5x8_PA-CF/`) | Verification Artifact |
|---|---|---|---|
| **Thin outer disc webs (`0.50 mm` S2, `1.00 mm` S1)** *(🔴 Critical — V2.1 review)* | V2.1 flagged `THIN_OUTER_WEB` (`0.50 mm` S2 Disc 1, `0.70 mm` S2 Disc 2, `1.00 mm` S1) — unprintable on `0.6 mm` nozzle | **All 4 discs `≥ 2.15–2.75 mm` everywhere (`0` `THIN_WEB` warnings!):** Unifying cam bearings to **`6803-2RS` (`17×26×5`, 2 flush per Stage 2 disc)** & adjusting Stage 2 `obcd = 24.5 mm` / Stage 1 `R = 40 mm` (`HK0808`) raised exact OCCT midplane walls to **`2.500 mm` (S2 Disc 1)**, **`2.664 mm` (S2 Disc 2)** (`2.750 mm` inner) and **`2.300 / 2.150 mm` (S1 both discs)** = `3.6–4.6×` a `0.6 mm` nozzle, with **ZERO torque loss!** | [`disc_walls.txt`](01_BEST_V2_5x8_PA-CF/inspection/disc_walls.txt) · [`stage2_8to1/report.json`](01_BEST_V2_5x8_PA-CF/stage2_8to1/report.json) |
| **DIN 6885-A rounded-end key effective length (DIN 6892)** *(🔴 Critical — V2.1 review)* | V2.1's `3×3×8 mm` Form A coupler key had `l_eff = 5.0 mm` (`2.18 N·m` key-only vs `2.95 N·m` design) and straight-ended CAD | **True Form A rounded-end CAD + `2×2×18 mm` DIN 6885-A coupler key (`l_eff = 16.0 mm` per DIN 6892):** Key-only PA-CF bearing capacity is **`3.66 N·m`** (`1.89×` running `1.94 N·m`, **`1.24×` design `2.95 N·m` BEFORE split-clamp friction!**), with all 3 keys modeled with true rounded ends | [`stage2_8to1/step/zero_cnc_coupler_key.step`](01_BEST_V2_5x8_PA-CF/stage2_8to1/step/zero_cnc_coupler_key.step) · Section 3B below |
| **Clearance-derated torque & Stage 1 bottleneck** *(🔴 Critical)* | V1 `6.32 N·m`; V2 Stage 1 bottlenecked system to `16.69 N·m` | **True system `Cap_clr = 17.46 N·m` (`+20.4%` above `14.50 N·m` run):** Stage 1 (`t = 17 mm`) delivers `2.546 N·m` (`19.02 N·m` reflected > Stage 2 `17.46 N·m`; `Cap_id = 22.60 N·m`, **`Yield = 58.8 N·m`** = `2.67×` design load!). Even `options/loose/` (`0.070 mm` rad) retains **`17.53 N·m`** | [`stage1_5to1/report.json`](01_BEST_V2_5x8_PA-CF/stage1_5to1/report.json) · [`stage2_8to1/report.json`](01_BEST_V2_5x8_PA-CF/stage2_8to1/report.json) · [`sensitivity.csv`](01_BEST_V2_5x8_PA-CF/inspection/sensitivity.csv) |
| **Custom CNC shafts & hardened steel drilling** *(🔴 High)* | V1 lathe shafts; V2 required cross-drilling HRC 60+ `100Cr6` rods | **100% Zero-CNC & 100% Zero-Steel-Drilling (Unified `Ø8` Hardware):** Commercial **DIN 6885-A pre-keyed `Ø8` shafts** on BOTH stages (`Ø8×70 mm` S1, `Ø8×130 mm` S2) + `2×` commercial **`0810` (`Ø8×Ø10×8`) steel/bronze sleeve bushings** seating Stage 2 inside `6000` (`10×26×8`) bearings + identical flip-to-phase printed keyed PA-CF cam sleeves inside `6803-2RS` bearings + `$3` metal `Ø8→Ø8` motor coupler. **ZERO holes drilled anywhere!** | [`stage2_8to1/step/zero_cnc_steel_rod.step`](01_BEST_V2_5x8_PA-CF/stage2_8to1/step/zero_cnc_steel_rod.step) · [`stage2_8to1/step/zero_cnc_bushing_input.step`](01_BEST_V2_5x8_PA-CF/stage2_8to1/step/zero_cnc_bushing_input.step) |
| **Tight `0.030 mm` radial output hole clearance** *(🟠 Medium)* | V2 `standard` used `hole_clearance = 0.06` (`0.030 mm` rad) | **Uniform FDM-friendly true radial clearances across all 3 drop-in disc tiers:** `tight` (`0.040 mm` rad → `4.66 mm` lost motion @ 550 mm), **default `standard`** (`0.050 mm` rad everywhere → `5.82 mm`), `loose` (`0.070 mm` rad → `8.16 mm`, `17.53 N·m`) + upgraded [`fit/`](01_BEST_V2_5x8_PA-CF/fit/) gauge bar | [`stl_kinematics.txt`](01_BEST_V2_5x8_PA-CF/inspection/stl_kinematics.txt) · [`fit/`](01_BEST_V2_5x8_PA-CF/fit/) |
| **Ø8 mm output shaft stress & `126 mm` adapter OD** *(🟠 High / 🟡 Med)* | V1 Ø8 shaft only; `126 mm` adapter | **Option A (Recommended):** Heavy-duty `Ø84 mm` arm flange (`4× M6`, `6× Ø4×12` shear pins on `Ø40 mm` `6808`-supported boss, `10.0 mm` frame gap). **Option B (Drop-In):** NEMA 23 faceplate + drill-free keyed `Ø8` hardened steel shaft. **Strictly `Ø120.000 mm` OD everywhere!** | [`occt_static.txt`](01_BEST_V2_5x8_PA-CF/inspection/occt_static.txt) · [`option_a_flange84/`](01_BEST_V2_5x8_PA-CF/interstage_parts/option_a_flange84/) |

---

## 2. Independent Digital Verification Results (V2.2)

1. **Exact OCCT Midplane Disc Wall Thickness Verification ([`inspection/disc_walls.txt`](01_BEST_V2_5x8_PA-CF/inspection/disc_walls.txt)):**
   - Evaluated via `BRepExtrema_DistShapeShape` on exact `Z = t/2` midplane section wires across all 4 cycloidal discs and all 3 clearance tiers (`target ≥ 2.00 mm`):
     - **Default `standard` (`0.050 / 0.050 mm` rad):**
       - Stage 1 (`5:1`) Disc 1 & Disc 2: **`outer_web = 2.300 mm`**, **`inner_web = 2.150 mm`**, `hole_to_hole = 8.300 mm` (**PASS**)
       - Stage 2 (`8:1`) Disc 1: **`outer_web = 2.500 mm`** (`5×` V2.1's `0.50 mm`!), **`inner_web = 2.750 mm`**, `hole_to_hole = 11.301 mm` (**PASS**)
       - Stage 2 (`8:1`) Disc 2: **`outer_web = 2.664 mm`** (`3.8×` V2.1's `0.70 mm`!), **`inner_web = 2.750 mm`**, `hole_to_hole = 11.301 mm` (**PASS**)
     - `tight` (`0.040 mm` rad): `2.320 / 2.160 mm` (S1), `2.520 & 2.684 / 2.760 mm` (S2) (**PASS**)
     - `loose` (`0.070 mm` rad): `2.260 / 2.130 mm` (S1), `2.460 & 2.624 / 2.730 mm` (S2) (**PASS**)
2. **Exhaustive All-Solids OCCT Interference Check ([`inspection/occt_static.txt`](01_BEST_V2_5x8_PA-CF/inspection/occt_static.txt)):**
   - **`full_40to1_v2_flange84.step` (Option A):** `2,658` valid OCCT solids (including all DIN 6885-A rounded-end keys, unified `Ø8` shafts & `0810` bushings) · `9,785` overlapping bounding-box pairs evaluated with `BRepAlgoAPI_Common` · **`0` interferences (`> 0.001 mm³`)** · Exact Max OD **`120.000 mm`** · Length **`270.00 mm`** (`Z = -142.00 .. +128.00`).
   - **`full_40to1_v2_nema23_8mm.step` (Option B):** `2,661` valid OCCT solids · `9,798` overlapping bounding-box pairs evaluated · **`0` interferences (`> 0.001 mm³`)** · Exact Max OD **`120.000 mm`** · Length **`300.00 mm`** (`Z = -172.00 .. +128.00`).
3. **Direct Exported-STL Kinematic Clearance Verification ([`inspection/stl_kinematics.txt`](01_BEST_V2_5x8_PA-CF/inspection/stl_kinematics.txt)):**
   - Evaluated at `0.5°` input steps over a full output revolution on the actual `Z = 0` STL triangles for BOTH stages across all 3 uniform radial clearance tiers:
     - `tight` (`0.040 / 0.040 mm` rad): S1 min ring `0.0360 mm`, out `0.0400 mm` · S2 min ring `0.0375 mm`, out `0.0400 mm` (**PASS**)
     - `standard` (`0.050 / 0.050 mm` rad): S1 min ring `0.0460 mm`, out `0.0500 mm` · S2 min ring `0.0475 mm`, out `0.0500 mm` (**PASS**)
     - `loose` (`0.070 / 0.070 mm` rad): S1 min ring `0.0660 mm`, out `0.0700 mm` · S2 min ring `0.0676 mm`, out `0.0700 mm` (**PASS**)
4. **Worst-Case Contact Pressure Sensitivity ([`inspection/sensitivity.csv`](01_BEST_V2_5x8_PA-CF/inspection/sensitivity.csv)):**
   - At `14.5 N·m` running torque (`50/50` sharing with clearance concentration): Stage 1 (`t = 17 mm`) = **`40.86 MPa`** (`1.10×` margin to `45 MPa` ref), Stage 2 (`t = 40 mm`) = **`43.37 MPa`** (`1.04×` to `45 MPa` ref).
   - **Honest sensitivity limits (unchanged physics for polymer-on-steel Hertz contact):** Under uneven `75/25` disc sharing with clearance at `14.5 N·m`, peak Hertz stress rises to `50.04 MPa` (S1) / **`53.11 MPa`** (S2), and `59.81 MPa` (S1) / **`63.48 MPa`** (S2) under `70%` edge loading. At `22.0 N·m` intermittent design load, `50/50` with clearance is `50.33 MPa` (S1) / **`53.42 MPa`** (S2) (below `PA6-CF` momentary yield contact limit `~109 MPa`, above the `45 MPa` continuous fatigue reference). Print calibration, conditioning, and equal two-disc contact inspection (marking compound) remain mandatory before loaded testing.
5. **Honest Mass & Backlash Accounting:**
   - **Mass:** Core Stage 1 BOM (`913.4 g`) + Core Stage 2 BOM (`2,372.4 g`) = **`3.29 kg`** (`64 g` lighter than V2.1's `3.35 kg` core stages). Adding the motor spacer, inter-stage housing adapter, coupler, Option A front plate & `Ø84` flange (`~485 g` printed PA-CF at 65–100% fill) + commercial coupler & tie-rod hardware (`~75 g` net delta) brings the **complete assembled Option A unit (excluding motor)** to **`~3.85 kg`** (or **`~3.05 kg`** total for `#3 Hybrid` with a COTS `5:1` planetary stage!).
   - **Backlash / Lost Motion @ 550 mm arm tip (`cycloidgen` exact):**
     - `tight` (`0.040 mm` rad): geometric lost motion `29.1 arcmin` (**`4.66 mm`**); total backlash incl. elastic windup `42.4 arcmin` (`6.79 mm`).
     - `standard` (`0.050 mm` rad): geometric lost motion `36.4 arcmin` (**`5.82 mm`**); total backlash incl. elastic windup `49.8 arcmin` (`7.97 mm`).
     - `loose` (`0.070 mm` rad): geometric lost motion `51.0 arcmin` (**`8.16 mm`**); total backlash incl. elastic windup `64.7 arcmin` (`10.35 mm`).

---

## 3. Transparent First-Order Analytical Stress Checks (Unverified by FEA or Bench Test)

> All estimates below are **first-order analytical mechanics checks** assuming nominal dimensions and uniform contact across each bearing face. Real FDM anisotropy, print-fit tolerances, and dynamic shock require bench validation.

### A. Stage 2 Output Pin Support: Cantilever vs. Simply-Supported (`output_pin_bridge`)
- Stage 2 output pins: `5× Ø8.0 × 90 mm` hardened `100Cr6` steel dowels on `R = 24.5 mm` (`Ø49.0 mm` BCD), disc stack `L = 81.0 mm`, socket depth in PA-CF carrier `t_c = 6.0 mm` (`4.0 mm` nominal engagement on standard `90 mm` pin), bridge thickness `4.8 mm` (`3.7 mm` nominal engagement).
- At `22.0 N·m` output torque (assuming 2.5 active pins, `F_pin ≈ 359 N` per loaded pin at mid-span `a ≈ 41 mm`):
  - **Without bridge (cantilevered pin):** Pin reaction moment at carrier socket `M = F × a ≈ 14.7 N·m`. Linear triangular bearing stress in a `5 mm` deep socket `σ_b ≈ 6M / (d × t²) ≈ 442 MPa` (far above PA-CF `65 MPa` compressive yield — sockets would ovalize immediately!), and steel pin tip deflection `δ ≈ F a³ / (3 E I) ≈ 0.195 mm`.
  - **With front support bridge (simply-supported pin, ideally aligned):** Each end carries `~F/2 ≈ 180 N` in direct shear (zero net reaction moment if pin seats flush in both plates). Uniform socket bearing pressure `σ_b ≈ (F/2) / (d × t_eng) ≈ 180 / (8 × 3.7) ≈ 6.1 MPa` (with a `2×` uneven-contact factor: `~12.1 MPa`, well below `65 MPa`!), and steel pin mid-span deflection `δ ≈ F L³ / (48 E I) ≈ 0.094 mm`.
  - **Practical caveat:** Real print clearance (`0.05 mm`) lets the pin tilt slightly before engaging the bridge; laser-cutting `dxf/output_pin_bridge_laser_5mm.dxf` from **5 mm steel** (`~$2`) eliminates polymer creep in the bridge completely.

### B. Zero-CNC & Zero-Steel-Drilling Unified `Ø8` DIN 6885-A Keyed Cam Cartridges (DIN 6892 Verified!)
- **Stage 2 (`8:1`, commercial `Ø8 × 130 mm` DIN 6885 pre-keyed shaft + `2×2×80 mm` cam key + `2×2×18 mm` coupler key + `2× 0810` sleeve bushings):**
  - Stage 2 input torque at `14.5 N·m` running / `22.0 N·m` design (`η = 93.37%`): `T_in = 1.94 N·m` (run) / **`2.95 N·m`** (design).
  - **Inter-stage coupler key (`2×2×18 mm` DIN 6885-A rounded-end, per DIN 6892):** Effective supporting length `l_eff = l - b = 18.0 - 2.0 = 16.0 mm`. Conservative PA-CF hub flank engagement `h_eff = 0.8 mm` at `r_mean = 4.4 mm` (`65 MPa` compressive yield):
    - **Key-only PA-CF bearing capacity:** `0.8 × 16.0 × 65 × 0.0044 =` **`3.66 N·m`** (**`1.89×` running load, `1.24×` design load BEFORE any M4 split-clamp friction!**).
    - Adding tangential `M4` split-clamp friction (`~3.0 N·m` nominal) gives **`~6.7 N·m` combined (`~2.3×` design torque)** without relying on clamp friction to clear `2.95 N·m`.
    - Steel key shear stress @ `22.0 N·m` = **`23.0 MPa`** (`< 10%` of C45 shear yield).
    - Unified `Ø8` steel shaft torsional shear stress @ `22.0 N·m` = **`29.3 MPa`** (`< 12%` of C45 shear yield).
  - **Stage 2 cam sleeves (`Ø17 × 40 mm`, `e = 2.7 mm`, `Ø8.12` + `2×2` keyway at `+Y`):** Exact OCCT measured minimum wall thickness = **`1.710 mm`** (`2.9×` a `0.6 mm` nozzle), fully encased inside `2× 6803-2RS` (`17×26×5`) hardened steel inner rings per disc (`L10 = 114,070 h` single, `>900,000 h` paired!). Flipping copy #2 upside-down (`180°` around Y) gives exact `180°` phase on the **same `2×2×80 mm` DIN 6885-A key** (`l_eff = 78.0 mm` → **`17.85 N·m`** PA-CF bearing capacity = **`6.06×` design torque**; steel key shear `4.72 MPa`).
  - **Shaft bearing interface:** Two commercial ISO 3547 **`0810` (`Ø8 ID × Ø10 OD × 8 mm`) steel/bronze sleeve bushings** adapt the `Ø8` shaft into the two `6000` (`10×26×8`) shaft support bearings (zero thin plastic sleeves!).
- **Stage 1 (`5:1`, commercial `Ø8 × 70 mm` DIN 6885 pre-keyed shaft + `2×2×32 mm` DIN 6885-A cam key):**
  - Motor torque ≤ `1.26 N·m` (`0.99 N·m` @ `2.2 A` DM542 cap). Coupled via commercial `$3` metal `Ø8→Ø8` rigid coupler (zero bare plastic on motor shaft).
  - Cam sleeve (`Ø17 × 17 mm`, `e = 2.8 mm`): exact OCCT measured minimum wall = **`1.610 mm`** (`2.7×` nozzle), enclosed inside `6803-2RS` inner rings (`L10 = 2.48M h`). Key (`2×2×32 mm`, `l_eff = 30.0 mm`) PA-CF bearing capacity = **`6.86 N·m`** (**`6.93×` @ `2.2 A` fuse**, **`5.45×` full motor stall**!).

### C. Output Interface Comparison (Option A vs. Option B)
- **Option A (`output_arm_flange_84mm.stl` — RECOMMENDED):** `6× Ø4.0 × 12 mm` hardened steel radial shear pins at `R = 20.0 mm` locking the `Ø84 mm` flange onto Stage 2's `Ø40 mm` (`6808`-supported, `7.0 mm` wall) boss. First-order PA-CF bearing capacity (`6 × 4 mm × 5 mm × 65 MPa × 0.020 m`) ≈ **`156 N·m`** (`7×` design torque; even with only 2 pins active: `52 N·m`). Arm bolts via `4× M6` on `Ø68 mm` BCD (`48.08 mm` square).
- **Option B (`nema23_output_faceplate.stl` + keyed `Ø8 mm` steel shaft — Drop-In Only):** Solid `Ø8.0 mm` shaft torsional shear stress $\tau = 16T/(\pi d^3)$ is **`144.2 MPa`** @ `14.5 N·m`, **`218.8 MPa`** @ `22.0 N·m`, and **`327.3 MPa`** @ `32.9 N·m` (`2.2 A` stall). **NEVER print the Ø8 shaft in plastic** — requires hardened `100Cr6` / `4140` pre-keyed `Ø8` steel shaft (`2×2×7 mm` DIN 6885-A key + commercial steel `Ø8 mm` flanged hub on `4× M4` `Ø24 BCD`).

---

## 4. Bench Qualification & Gravity Safety Plan (Before Lifting the 5 kg Arm)
1. **Print `fit/` gauges first** (`01..05`) in dry, conditioned PA-CF (`0.6 mm` hardened nozzle, `0.20 mm` layers); verify `6803`/`6000`/`608`/`6801` bearings AND your actual `Ø8` DIN 6885 keyed shaft + `2×2` key on `03_bearing_pin_tolerance_bar.stl`, adjusting slicer *XY Hole Compensation* before printing the 40 mm discs.
2. **Start with default `standard` (`0.050 mm` rad) or `options/loose/` (`0.070 mm` rad) discs** depending on gauge fit; hand-turn `40` input revolutions in both directions verifying smooth motion, zero binding, and exactly `1` output revolution.
3. **Motor speed-torque check:** At `83.2%` estimated 2-stage efficiency, `14.5 N·m` needs `~0.44 N·m` and `22.0 N·m` needs `~0.66 N·m` at the NEMA 23 shaft (`120–200 RPM`). Verify actual `23HS5628-8.0` + DM542 (`2.2 A` cap) pull-out torque on a guarded bench dynamometer before mounting the arm.
4. **Gravity protection:** Cycloidal drives can back-drive. Install an independent **normally-engaged power-off spring brake** and **secondary mechanical catch** before operating over people or hardware.
