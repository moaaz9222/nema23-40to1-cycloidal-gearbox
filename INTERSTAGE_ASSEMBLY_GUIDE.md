# V2.2 Zero-Thin-Web · Zero-CNC · Zero-Steel-Drilling 3D-Printing & Assembly Guide — دليل طباعة وتجميع الإصدار V2.2

Every V2.2 variant (`01_BEST_V2_5x8_PA-CF`, `02_V2_5x8_PET-CF_annealed`) has **thick FDM-printable disc walls (`≥ 2.15–2.75 mm` across all 4 discs, `0` thin-web warnings!)**, **100% Zero-CNC (no lathe/mill)**, **100% Zero-Steel-Drilling (unified off-the-shelf `Ø8 mm` DIN 6885-A pre-keyed shafts & rounded-end parallel keys)**, **100% Zero-Support FDM (`0.6 mm` hardened nozzle)**, and **strictly `Ø120.000 mm` OD** with **`0` OCCT interferences across `9,785` / `9,798` pairs**.

---

## 1. Print Calibration Gauges FIRST (`fit/`)

Before printing the full 40 mm discs, print the 5 small gauges in `fit/` flat at 100% (`0.6 mm` hardened nozzle, `0.20 mm` layers, dry conditioned PA-CF / annealed PET-CF):

1. **`fit/01_nema23_mount_120_gauge.stl`** — Verify NEMA 23 `47.14²` M5 bolts, `Ø38.1` pilot, and `Ø120 mm` envelope on your robot.
2. **`fit/02_arm_flange_84_gauge.stl`** — Verify `Ø84 mm` arm flange (`4× M6` on `Ø68 BCD`) if using **Option A**.
3. **`fit/03_bearing_pin_tolerance_bar.stl`** — Test real fits with your unified **`6803` / `6000` (`Ø26 OD`)**, `608`, `6801` bearings, **`Ø8` pre-keyed shaft + `2×2` DIN 6885-A key**, and `Ø8` output steel dowels. Adjust slicer *XY Hole Compensation* (never scale the whole model!) until bearings press snugly and keys slide smoothly with zero wobble.
4. **`fit/04_stage1_disc_4mm_slice.stl` & `fit/05_stage2_disc_4mm_slice.stl`** — Test rolling mesh smoothness on pins before printing full discs.
5. **Choose your disc clearance tier** (same housing & pins — all uniform true radial clearances & all webs `≥ 2.13–2.76 mm`!):
   - `options/tight/` (`0.04 / 0.08 mm` → **`0.040 mm` true radial** everywhere, `4.66 mm` lost motion @ 550 mm, `Cap_clr = 17.42 N·m`) — for finely calibrated printers.
   - **Default `standard`** `stage*/stl/disc_1.stl`, `disc_2.stl` (`0.05 / 0.10 mm` → **`0.050 mm` true radial** everywhere, `5.82 mm` lost motion, **`Cap_clr = 17.46 N·m`**) — recommended FDM starting point.
   - `options/loose/` (`0.07 / 0.14 mm` → **`0.070 mm` true radial** everywhere, `8.16 mm` lost motion, **`Cap_clr = 17.53 N·m`**) — forgiving FDM fallback.

---

## 2. All V2.2 Zero-Support Printed Parts (Oriented Flat on `Z = 0`!)

| Part STL | Qty | Supports | Layer / Walls / Infill | Role |
|---|---:|---|---|---|
| `stage1_5to1/stl/zero_cnc_cam_sleeve.stl` | **2** | NONE | 0.20 mm / 6 walls / **100%** | Identical `Ø17×17 mm` keyed cams (`e=2.8`, `2×2` keyway at `+Y`, min wall `1.61 mm`); **flip copy #2 upside-down (`180°` around Y)** on the same `2×2×32` key inside `6803-2RS`! |
| `stage1_5to1/stl/zero_cnc_collar_input.stl` & `_output.stl` | 1 ea | NONE | 0.20 mm / **100%** | `Ø8 → Ø12` bearing sleeves seating inside Stage 1's `6801` bearings |
| `stage2_8to1/stl/zero_cnc_cam_sleeve.stl` | **2** | NONE | 0.20 mm / 6 walls / **100%** | Identical `Ø17×40 mm` keyed cams (`e=2.7`, `2×2` keyway at `+Y`, min wall `1.71 mm`); **flip copy #2 upside-down (`180°` around Y)** on the same `2×2×80` key inside `2× 6803-2RS` per disc! |
| `stage2_8to1/stl/zero_cnc_spacer_input.stl` & `_output.stl` | 1 ea | NONE | 0.20 mm / **100%** | Exact `Ø8.12 → Ø14.0` printed shaft spacers (`2.0 mm` & `9.0 mm`) locating Stage 2 cams between `0810` bushings / `6000` bearings |
| `stage*/stl/zero_cnc_cam_spacer.stl` | 1 ea | NONE | 0.20 mm / **100%** | `1.0 mm` keyed central separator between Cam 1 & Cam 2 |
| `stage*/stl/output_flange.stl` | 1 ea | NONE | 0.20 mm / 6 walls / **100%** | Socketed carrier plates (`Ø8.05 mm` through-sockets — NO fused plastic pins!) |
| `stage2_8to1/stl/output_pin_bridge.stl` | 1 | NONE | 0.20 mm / **100%** *(or **5 mm laser steel** via `dxf/output_pin_bridge_laser_5mm.dxf`!)* | Recessed front support ring (`Ø70×Ø34×4.8 mm`) double-supporting all 5 `Ø8×90` Stage 2 steel dowels |
| `interstage_parts/nema23_motor_spacer.stl` | 1 | NONE | 0.25 mm / 5 walls / 45% | `Ø82×30 mm` spacer housing `$3` commercial metal `Ø8→Ø8` rigid coupler (zero bare plastic on motor shaft!) |
| `interstage_parts/interstage_housing_adapter.stl` | 1 | NONE | 0.25 mm / 5 walls / 45% | **Strictly `Ø120.0 × 32 mm`** coaxial adapter linking Stage 1 (`Ø104`) to Stage 2 (`Ø120`, `+30°`) with dual M4 access windows |
| `interstage_parts/interstage_shaft_coupler.stl` | 1 | NONE | 0.20 mm / **100%** | `Ø46×30 mm` split-clamp + **DIN 6885-A `2×2×18 mm` keyed** coupler (`Ø30` S1 boss → `Ø8` S2 keyed shaft — **`3.66 N·m` key-only capacity**!) |
| **Option A (Recommended):** `option_a_flange84/front_frame_plate_nema23.stl` + `output_arm_flange_84mm.stl` | 1 ea | NONE | 0.20–0.25 mm / 6 walls / 60–100% | Heavy-duty **`Ø84 mm` arm flange (`4× M6` on `Ø68 BCD`)** + NEMA 23 front frame plate (`10.0 mm` axial bracket gap!) |
| **Option B (Drop-In):** `option_b_nema23_dropin/nema23_output_faceplate.stl` + `output_8mm_shaft_adapter.stl` | 1 ea | NONE | 0.20–0.25 mm / 6 walls / 50–100% | Exact `57.2²` NEMA 23 output nose + `Ø38` pilot + `608-2RS` bearing + keyed hub for hardened `Ø8×51 mm` keyed steel shaft |

---

## 3. Off-the-Shelf Hardware Needed (Unified `Ø8` Shafts & `6803` Bearings · 100% Zero Drilling!)

- **Commercial DIN 6885-A Pre-Keyed `Ø8` Shafts & Rounded-End Parallel Steel Keys (ZERO holes to drill!):**
  - Stage 1: **`1× Ø8 × 70 mm` pre-keyed steel shaft (`2×2 mm` keyway)** + **`1× 2×2×32 mm` DIN 6885-A rounded-end key**.
  - Stage 2: **`1× Ø8 × 130 mm` pre-keyed steel shaft (`2×2 mm` keyway)** + **`1× 2×2×80 mm` DIN 6885-A cam key** + **`1× 2×2×18 mm` DIN 6885-A coupler key** (`l_eff = 16.0 mm` per DIN 6892 → `3.66 N·m` key-only!).
- **2× Commercial ISO 3547 `0810` Sleeve Bushings (`Ø8 ID × Ø10 OD × 8 mm`, steel/bronze):** Seat Stage 2's unified `Ø8` keyed shaft cleanly inside the two `6000` (`10×26×8`) shaft support bearings.
- **Unified Cam Bearings (`6× 6803-2RS`, `17×26×5 mm`):** `2` in Stage 1 (`1` per disc) + `4` in Stage 2 (`2` flush at opposite faces of each `40 mm` disc!).
- **1× Commercial Metal `Ø8 → Ø8 mm` Rigid Clamping Shaft Coupler** (`Ø16 × 25 mm`, aluminum/steel, `~$3`) — mounts inside `nema23_motor_spacer`.
- **4× `M5 × 45` SHCS** — pass through NEMA 23 motor flange + `nema23_motor_spacer` straight into Stage 1's captured M5 nuts.
- **6× `M4 × 95` SHCS + 6× M4 hex nuts + narrow washers** — clamp Stage 1 (`t = 17 mm`, `R = 49 mm`) onto the `32 mm` `interstage_housing_adapter`.
- **6× `M4 × 162 mm` threaded rods (Grade 8.8+) + 12× M4 hex nuts + narrow `Ø8 mm` washers** — clamp Option A/B front flange + Stage 2 + `interstage_housing_adapter` (`R = 56.25 mm`); top 6 M4 nuts sit openly on the `Ø120 mm` adapter top ledge (flat side radial → stays 100% inside `Ø120.0 mm`!).
- **Output Flange Hardware:**
  - *Option A:* `6× Ø4×12 mm` hardened steel shear pins (locking `output_arm_flange_84mm` onto Stage 2's `Ø40 mm` boss) + `4× M6` hex nuts (arm) + `4× M5` hex nuts (frame plate).
  - *Option B:* `1× 608-2RS` bearing + `4× Ø4×12 mm` steel pins + `1× Ø8×51 mm` **hardened `100Cr6`/`4140` keyed steel shaft (`2×2` keyway inner + `0.5 mm` D-flat nose)** + `1× 2×2×7 mm` DIN 6885-A key + commercial `Ø8 mm` steel flanged coupler (`4× M4×12` + `4× M4` nuts) + `4× M5` nuts.

---

## 4. Assembly Sequence (Quick Order)

1. **Assemble Unified `Ø8` Zero-Drill Keyed Cam Cartridges:** Press `6803-2RS` into Stage 1 discs (`1` each) and `2× 6803-2RS` flush at both faces of each Stage 2 disc (`4` total). Drop the DIN 6885-A steel key (`2×2×32` S1, `2×2×80` S2) into the `Ø8` pre-keyed shaft, slide Cam 1 + keyed `zero_cnc_cam_spacer` + **Cam 2 flipped upside-down (`180°` around Y)** onto the key! Slide the two `zero_cnc_spacer_input/output` sleeves and two `0810` steel/bronze bushings onto Stage 2's `Ø8` shaft before seating inside the `6000` shaft support bearings.
2. **Assemble Stage 1 onto `interstage_housing_adapter`:** Insert `6× Ø8×40` DIN 6325 steel dowels into Stage 1's socketed `output_flange`, bolt Stage 1 down onto the `32 mm` adapter (`6× M4×95`), and bolt `nema23_motor_spacer` + commercial metal `Ø8→Ø8` coupler + NEMA 23 motor (`4× M5×45`) on top.
3. **Assemble Stage 2 with Front Support Bridge:** Seat the `5× Ø8×90` hardened steel dowels (`50× HK0808` rollers) into Stage 2's socketed `output_flange` (`Ø49 mm` BCD), stack Disc 1 & Disc 2 (enjoying their thick `≥ 2.50 mm` walls!), press `output_pin_bridge` (printed or 5 mm laser steel!) over the 5 dowel tips, and close with the recessed Stage 2 `input_end_plate` (bridge drops cleanly into its `5.5 mm` pocket!).
4. **Couple Stages Coaxially (Zero Steel Drilling · DIN 6892 Verified!):** Pre-load `interstage_shaft_coupler` onto Stage 1's `Ø30 mm` boss, drop the **`2×2×18 mm` DIN 6885-A rounded-end key** into Stage 2's protruding `Ø8` shaft keyway, rotate Stage 2 `+30°` so the key aligns cleanly with the coupler's `120°` keyway slot, slide together, and tighten the `M4` split-clamp bolts + `M4` set-screw through the 2 side windows! Install Option A (`front_frame_plate_nema23` + `output_arm_flange_84mm` pinned with `6× Ø4×12`) OR Option B (`output_8mm_shaft_adapter` + `nema23_output_faceplate` + `608-2RS` + keyed `Ø8` shaft + `2×2×7` key).
5. **Tighten the `6× M4×162` Stage 2 tie rods** evenly in a star pattern, verify smooth 40-turn hand rotation, and set the **DM542 driver current fuse to `2.2 A`**.
