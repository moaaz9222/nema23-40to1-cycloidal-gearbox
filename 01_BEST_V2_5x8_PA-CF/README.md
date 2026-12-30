# ★ #1 BEST CHOICE (V2 Zero-CNC) — `5:1 × 8:1` (40:1) in PA-CF (PA6-CF)

- **Strictly `Ø120.000 mm` OD everywhere** (`Stage 1 Ø104`, `Adapter Ø120.0`, `Stage 2 Ø120.0`, `Frame Plate Ø120.0`).
- **Clearance-Derated Continuous Capacity:** **`17.46 N·m`** (`+20%` above `14.50 N·m` run; ideal `22.60 N·m`; **Momentary Yield `80.6 N·m`** = `3.66×` design load!).
- **100% Zero-CNC Default:** Stock hardened `100Cr6` linear rods (`Ø8×65`, `Ø10×120`) + printed PA-CF cam sleeves inside ball cam bearings (`6803-2RS` / `6804-2RS`) + commercial metal `Ø8→Ø8` rigid coupler on motor shaft.
- **Exhaustive Verification:** `0 / 9,274` OCCT overlaps (Option A) & `0 / 9,284` OCCT overlaps (Option B) — see [`inspection/occt_static.txt`](inspection/occt_static.txt), [`inspection/stl_kinematics.txt`](inspection/stl_kinematics.txt), [`inspection/sensitivity.csv`](inspection/sensitivity.csv), and [`../ENGINEERING_V2.md`](../ENGINEERING_V2.md).
- **Geometric Reversal @ 550 mm (3 drop-in disc tiers):** Tight (`options/tight/`) **`3.81 mm`** · Standard (`stl/`) **`4.72 mm`** · Loose (`options/loose/`) `7.96 mm` (`17.53 N·m` Cap_clr).
- **Full Connected STEP Assemblies:**
  - Option A (Recommended `Ø84 mm` Arm Flange + NEMA 23 Frame Plate, `10 mm` gap): [`full_40to1_v2_flange84.step`](full_40to1_v2_flange84.step)
  - Option B (Exact NEMA 23 Drop-In Faceplate + `608-2RS` + Hardened `Ø8 mm` Shaft): [`full_40to1_v2_nema23_8mm.step`](full_40to1_v2_nema23_8mm.step)
- **Start Here:** Print calibration gauges in [`fit/`](fit/) first, then follow [`../INTERSTAGE_ASSEMBLY_GUIDE.md`](../INTERSTAGE_ASSEMBLY_GUIDE.md).
- **Optional 5 mm Laser-Cut Steel Bridge DXF:** [`stage2_8to1/dxf/output_pin_bridge_laser_5mm.dxf`](stage2_8to1/dxf/output_pin_bridge_laser_5mm.dxf)
