# ★ #1 BEST CHOICE (V2.1 Zero-CNC · Zero-Steel-Drilling) — `5:1 × 8:1` (40:1) in PA-CF (PA6-CF)

- **Strictly `Ø120.000 mm` OD everywhere** (`Stage 1 Ø104`, `Adapter Ø120.0`, `Stage 2 Ø120.0`, `Frame Plate Ø120.0`).
- **True System Clearance-Derated Continuous Capacity:** **`17.46 N·m`** (`+20.4%` above `14.50 N·m` run; Stage 1 `t = 17 mm` gives `20.35 N·m` reflected so Stage 1 is NO LONGER a bottleneck!; ideal `22.60 N·m`; **Momentary Yield `80.6 N·m`** = `3.66×` design load!).
- **100% Zero-CNC & 100% Zero-Steel-Drilling:** Commercial off-the-shelf DIN 6885-A pre-keyed steel shafts (`Ø8×70 mm` w/ `2×2×32` steel key S1; `Ø10×120 mm` w/ `3×3×80` cam key + `3×3×8` coupler key S2) + identical overhang-free printed keyed PA-CF cam sleeves (flip copy #2 upside-down for exact 180° phasing!) inside ball cam bearings (`6803-2RS` / `6804-2RS`) + commercial metal `Ø8→Ø8` rigid coupler on motor shaft. **ZERO holes drilled in any steel shaft!**
- **Exhaustive Verification:** `0 / 9,629` OCCT overlaps (Option A, `2,640` solids) & `0 / 9,642` OCCT overlaps (Option B, `2,643` solids) — see [`inspection/occt_static.txt`](inspection/occt_static.txt), [`inspection/stl_kinematics.txt`](inspection/stl_kinematics.txt), [`inspection/sensitivity.csv`](inspection/sensitivity.csv), and [`../ENGINEERING_V2.md`](../ENGINEERING_V2.md).
- **Uniform True Radial Clearances (3 drop-in disc tiers):** Tight (`options/tight/`, `0.040 mm` rad) **`4.55 mm`** · Default Standard (`stl/`, `0.050 mm` rad) **`5.68 mm`** · Loose (`options/loose/`, `0.070 mm` rad) `7.96 mm` (`17.53 N·m` Cap_clr).
- **Full Connected STEP Assemblies:**
  - Option A (Recommended `Ø84 mm` Arm Flange + NEMA 23 Frame Plate, `10 mm` gap): [`full_40to1_v2_flange84.step`](full_40to1_v2_flange84.step)
  - Option B (Exact NEMA 23 Drop-In Faceplate + `608-2RS` + Drill-Free Keyed `Ø8 mm` Shaft): [`full_40to1_v2_nema23_8mm.step`](full_40to1_v2_nema23_8mm.step)
- **Start Here:** Print calibration gauges in [`fit/`](fit/) first (includes DIN 6885 keyed shaft test bores!), then follow [`../INTERSTAGE_ASSEMBLY_GUIDE.md`](../INTERSTAGE_ASSEMBLY_GUIDE.md).
- **Optional 5 mm Laser-Cut Steel Bridge DXF:** [`stage2_8to1/dxf/output_pin_bridge_laser_5mm.dxf`](stage2_8to1/dxf/output_pin_bridge_laser_5mm.dxf)
