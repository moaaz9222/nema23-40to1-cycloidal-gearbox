# V2 Zero-CNC 3D-Printing & Assembly Guide — دليل طباعة وتجميع الإصدار V2 بدون خراطة

Every V2 variant (`01_BEST_V2_5x8_PA-CF`, `02_V2_5x8_PET-CF_annealed`) is **100% Zero-CNC (no lathe or mill required)**, **100% Zero-Support FDM (0.6 mm hardened nozzle)**, and **strictly `Ø120.000 mm` OD** with **zero OCCT interference across `9,274` / `9,284` pairs**.

---

## 1. Print Calibration Gauges FIRST (`fit/`)

Before printing the full 40 mm discs, print the 5 small gauges in `fit/` flat at 100% (`0.6 mm` hardened nozzle, `0.20 mm` layers, dry conditioned PA-CF / annealed PET-CF):

1. **`fit/01_nema23_mount_120_gauge.stl`** — Verify NEMA 23 `47.14²` M5 bolts, `Ø38.1` pilot, and `Ø120 mm` envelope on your robot.
2. **`fit/02_arm_flange_84_gauge.stl`** — Verify `Ø84 mm` arm flange (`4× M6` on `Ø68 BCD`) if using **Option A**.
3. **`fit/03_bearing_pin_tolerance_bar.stl`** — Test real fits with your `6804`, `6000`/`6803`, `608` bearings, `Ø10` & `Ø8` linear rods, and `Ø3` cross-pins. Adjust slicer *XY Hole Compensation* (never scale the whole model!) until bearings press snugly without spinning or cracking.
4. **`fit/04_stage1_disc_4mm_slice.stl` & `fit/05_stage2_disc_4mm_slice.stl`** — Test rolling mesh smoothness on pins before printing full discs.
5. **Choose your disc clearance tier** (same housing & pins!):
   - `options/tight/` (`0.04 / 0.05 mm` → `3.81 mm` geometric tip reversal) — for finely calibrated printers.
   - Default `stage*/stl/disc_1.stl`, `disc_2.stl` (`0.05 / 0.06 mm` → `4.72 mm` reversal) — recommended starting point.
   - `options/loose/` (`0.07 / 0.14 mm` → `0.07 mm` true radial gap everywhere, `17.53 N·m` Cap_clr!) — forgiving FDM fallback.

---

## 2. All V2 Zero-Support Printed Parts (Oriented Flat on `Z = 0`!)

| Part STL | Qty | Supports | Layer / Walls / Infill | Role |
|---|---:|---|---|---|
| `stage1_5to1/stl/zero_cnc_cam_sleeve.stl` | **2** | NONE | 0.20 mm / 6 walls / **100%** | Identical `Ø17×14 mm` cams (`e=2.7`), mounted 180° opposed on stock `Ø8×65` rod inside `6803-2RS` |
| `stage1_5to1/stl/zero_cnc_collar_input.stl` & `_output.stl` | 1 ea | NONE | 0.20 mm / **100%** | `Ø8 → Ø12` bearing sleeves seating inside Stage 1's `6801` bearings |
| `stage2_8to1/stl/zero_cnc_cam_sleeve.stl` | **2** | NONE | 0.20 mm / 6 walls / **100%** | Identical `Ø20×40 mm` cams (`e=2.7`), mounted 180° opposed on stock `Ø10×120` rod inside `6804-2RS` |
| `stage*/stl/zero_cnc_cam_spacer.stl` | 1 ea | NONE | 0.20 mm / **100%** | `1.0 mm` central spacer between Cam 1 & Cam 2 |
| `stage*/stl/output_flange.stl` | 1 ea | NONE | 0.20 mm / 6 walls / **100%** | Socketed carrier plates (`Ø8.05 mm` through-sockets — NO fused plastic pins!) |
| `stage2_8to1/stl/output_pin_bridge.stl` | 1 | NONE | 0.20 mm / **100%** *(or **5 mm laser steel** via `dxf/output_pin_bridge_laser_5mm.dxf`!)* | Recessed front support ring double-supporting all 5 `Ø8×90` Stage 2 steel dowels |
| `interstage_parts/nema23_motor_spacer.stl` | 1 | NONE | 0.25 mm / 5 walls / 45% | `Ø82×30 mm` spacer housing `$3` commercial metal `Ø8→Ø8` rigid coupler (zero bare plastic on motor shaft!) |
| `interstage_parts/interstage_housing_adapter.stl` | 1 | NONE | 0.25 mm / 5 walls / 45% | **Strictly `Ø120.0 × 22 mm`** coaxial adapter linking Stage 1 (`Ø104`) to Stage 2 (`Ø120`, `+30°`) |
| `interstage_parts/interstage_shaft_coupler.stl` | 1 | NONE | 0.20 mm / **100%** | `Ø46×20 mm` split-clamp + `Ø3` cross-pin coupler (`Ø30` S1 boss → `Ø10` S2 steel rod) |
| **Option A (Recommended):** `option_a_flange84/front_frame_plate_nema23.stl` + `output_arm_flange_84mm.stl` | 1 ea | NONE | 0.20–0.25 mm / 6 walls / 60–100% | Heavy-duty **`Ø84 mm` arm flange (`4× M6` on `Ø68 BCD`)** + NEMA 23 front frame plate (`10.0 mm` axial bracket gap!) |
| **Option B (Drop-In):** `option_b_nema23_dropin/nema23_output_faceplate.stl` + `output_8mm_shaft_adapter.stl` | 1 ea | NONE | 0.20–0.25 mm / 6 walls / 50–100% | Exact `57.2²` NEMA 23 output nose + `Ø38` pilot + `608-2RS` bearing + hub for hardened `Ø8×51 mm` steel shaft |

---

## 3. Extra Off-the-Shelf Hardware Needed for Full Connected V2 Build

- **1× Commercial Metal `Ø8 → Ø8 mm` Rigid Shaft Coupler** (`Ø16 × 25 mm`, aluminum/steel, `~$3`) — mounts inside `nema23_motor_spacer`.
- **4× `M5 × 45` SHCS** — pass through NEMA 23 motor flange + `nema23_motor_spacer` straight into Stage 1's captured M5 nuts.
- **6× `M4 × 80` SHCS + 6× M4 hex nuts + narrow washers** — clamp Stage 1 (`R = 49 mm`) onto `interstage_housing_adapter`.
- **6× `M4 × 152 mm` threaded rods (Grade 8.8+) + 12× M4 hex nuts + narrow `Ø8 mm` washers** — clamp Option A/B front flange + Stage 2 + `interstage_housing_adapter` (`R = 56.25 mm`); top 6 M4 nuts sit openly on the `Ø120 mm` adapter top ledge (flat side radial → stays 100% inside `Ø120.0 mm`!).
- **Cross-pins (`DIN 6325` hardened steel):** `2× Ø3×14 mm` (S1 cams), `2× Ø3×18 mm` (S2 cams), `1× Ø3×36 mm` (inter-stage coupler → S2 `Ø10` rod).
- **Output Flange Hardware:**
  - *Option A:* `6× Ø4×12 mm` hardened steel shear pins (locking `output_arm_flange_84mm` onto Stage 2's `Ø40 mm` boss) + `4× M6` hex nuts (arm) + `4× M5` hex nuts (frame plate).
  - *Option B:* `1× 608-2RS` bearing + `4× Ø4×12 mm` steel pins + `1× Ø8×51 mm` **hardened `100Cr6`/`4140` steel shaft** + commercial `Ø8 mm` steel flanged coupler (`4× M4×12` + `4× M4` nuts) + `4× M5` nuts.

---

## 4. Assembly Sequence (Quick Order)

1. **Assemble Zero-CNC Cam Cartridges:** Press `2× 6803-2RS` into each Stage 1 disc and `2× 6804-2RS` flush at both faces of each Stage 2 disc (`4` total). Slide the 2 identical cam sleeves 180° opposed onto the stock hardened steel rod (`Ø8×65` for S1, `Ø10×120` for S2) with `zero_cnc_cam_spacer` between them and press in the `Ø3` DIN 6325 cross-pins.
2. **Assemble Stage 1 onto `interstage_housing_adapter`:** Insert `6× Ø8×35` steel dowels into Stage 1's socketed `output_flange`, bolt Stage 1 down onto the adapter (`6× M4×80`), and bolt `nema23_motor_spacer` + metal `Ø8→Ø8` coupler + NEMA 23 motor (`4× M5×45`) on top.
3. **Assemble Stage 2 with Front Support Bridge:** Seat the `5× Ø8×90` hardened steel dowels (`50× HK0808` rollers) into Stage 2's socketed `output_flange`, stack Disc 1 & Disc 2, press `output_pin_bridge` (printed or 5 mm laser steel!) over the 5 dowel tips, and close with the recessed Stage 2 `input_end_plate` (bridge drops cleanly into its `5.5 mm` pocket!).
4. **Couple Stages Coaxially:** Pre-load `interstage_shaft_coupler` onto Stage 1's `Ø30 mm` boss, rotate Stage 2 `+30°`, engage Stage 2's `Ø10 mm` steel rod into the coupler (lock cross-pin + clamp bolt + D-flat screw via the 2 side windows), and install Option A (`front_frame_plate_nema23` + `output_arm_flange_84mm` pinned with `6× Ø4×12`) OR Option B (`output_8mm_shaft_adapter` + `nema23_output_faceplate` + `608-2RS` + hardened `Ø8` shaft).
5. **Tighten the `6× M4×152` Stage 2 tie rods** evenly in a star pattern, verify smooth 40-turn hand rotation, and set the **DM542 driver current fuse to `2.2 A`**.
