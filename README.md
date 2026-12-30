# NEMA 23 — 40:1 Zero-CNC & Zero-Drill 3D-Printable Inline Cycloidal Gearbox (V2.1 Release)

> **Application:** Horizontal-axis robotic arm pitch joint — 5.0 kg uniform arm (550 mm), `13.49 N·m` static gravity torque, **`14.5 N·m` running torque**, **`22.0 N·m` design torque (SF = 1.5)**, 3–5 RPM output.  
> **Motor & Driver:** Usongshine `23HS5628-8.0` (NEMA 23, **Ø8.0 mm shaft**, 1.26 N·m holding @ 2.8 A) + 24 V DC + DM542 stepper driver (`2.2 A` cap).  
> **Print Process:** FDM with **`0.6 mm` hardened nozzle** (wide cycloidal lobes, **zero supports**, **uniform `0.050 mm` true radial clearances**!).  
> **Verification:** `cycloidgen` v8.0.0 (0/74 errors) + **Exhaustive OCCT All-Solids Interference Check (`0 / 9,629` & `0 / 9,642` pairs)** + **0.5° Exported-STL Kinematic Check (`PASS`)** + **Worst-Case Sensitivity Screen (`sensitivity.csv`)**.

---

## 🏆 V2.1 `#1 ★ BEST CHOICE` — [`01_BEST_V2_5x8_PA-CF/`](01_BEST_V2_5x8_PA-CF/)

![V2.1 Zero-CNC Zero-Drill 40:1 Assembly, Keyed Core Cartridge, Option A Flange, Option B NEMA 23 Face](full_40to1_assembly_preview.png)

> ### ★ #1 BEST CHOICE (V2.1 Zero-CNC · Zero-Steel-Drilling): [`01_BEST_V2_5x8_PA-CF/`](01_BEST_V2_5x8_PA-CF/)
> **Connected 2-Stage Inline `5:1 × 8:1 = 40:1` in PA-CF (PA6-CF) — 100% Zero-CNC, 100% Zero-Steel-Drilling, Zero-Support FDM, Strictly `Ø120.000 mm`!**
> - **✅ True System Clearance-Derated Capacity `17.46 N·m` (No Stage 1 Bottleneck!):** Stage 1 (`t = 17 mm`) delivers `2.723 N·m` → **`20.35 N·m`** reflected to output (`> 17.46 N·m` Stage 2; **`+20.4%`** above `14.50 N·m` running load; `Cap_id = 22.60 N·m`, **`Yield = 80.6 N·m`** = `3.66×` design load!). Even `options/loose/` (`0.070 mm` rad) retains **`17.53 N·m`**.
> - **✅ 100% Zero-CNC & 100% Zero-Steel-Drilling:** Off-the-shelf **DIN 6885-A pre-keyed steel shafts** (`Ø8×70 mm` w/ `2×2×32` steel key S1; `Ø10×120 mm` w/ `3×3×80` cam key + `3×3×8` coupler key S2) + identical overhang-free printed keyed PA-CF cam sleeves (flip copy #2 upside-down for exact 180° phase!) inside **self-contained steel ball cam bearings (`6803-2RS` / `6804-2RS`)** + `$3` commercial metal `Ø8→Ø8` rigid coupler on the motor shaft. **ZERO holes drilled in any steel shaft (Stage 1, Stage 2, Option A, or Option B)!**
> - **✅ Strictly `Ø120.000 mm` Max OD Everywhere:** Stage 1 (`Ø104 mm`) + Inter-Stage Adapter (**`Ø120.000 mm`**) + Stage 2 (`Ø120.000 mm`) + Front Plate (`Ø120.000 mm`).
> - **✅ Exhaustive OCCT & STL Verification:** **`0` interferences across `9,629` pairs** (Option A, `2,640` solids) and **`9,642` pairs** (Option B, `2,643` solids) + `0.5°` STL clearance check (`PASS` on all 3 uniform radial disc tiers).
> - **✅ Practical FDM Uniform Radial Clearances + Fit Kit (`fit/` & `options/`):** `tight` (`0.040 mm` rad → `4.55 mm` tip reversal), **default `standard`** (`0.050 mm` true radial everywhere → `5.68 mm` tip reversal), `loose` (`0.070 mm` true radial everywhere → `7.96 mm` reversal, `17.53 N·m`) — plus calibration bar testing bearings AND DIN 6885 keyed shafts!
> - **✅ Dual Interchangeable Output Ends (both included):**
>   - **Option A (Recommended):** Heavy-duty **`Ø84 mm` bolted arm flange** (`4× M6` on `Ø68 BCD`, `6× Ø4×12` steel shear pins on `Ø40 mm` `6808`-supported boss) + NEMA 23 front frame plate with **`10.0 mm` axial bracket gap** ([`full_40to1_v2_flange84.step`](01_BEST_V2_5x8_PA-CF/full_40to1_v2_flange84.step)).
>   - **Option B (NEMA 23 Drop-In):** Exact `57.2 × 57.2 mm` NEMA 23 output faceplate (`4× M5` captured nuts, `Ø38.0×2.0` pilot, `608-2RS` nose bearing, drill-free keyed `Ø8.0 mm` hardened steel shaft) ([`full_40to1_v2_nema23_8mm.step`](01_BEST_V2_5x8_PA-CF/full_40to1_v2_nema23_8mm.step)).
> - **✅ Socketed Carriers + Double-Supported Stage 2 Bridge (+ Laser DXF):** Separate DIN 6325 steel dowels (`6× Ø8×40` S1, `5× Ø8×90` S2) + recessed Stage 2 `output_pin_bridge.stl` + [`output_pin_bridge_laser_5mm.dxf`](01_BEST_V2_5x8_PA-CF/stage2_8to1/dxf/output_pin_bridge_laser_5mm.dxf) ready for 5 mm steel laser cutting.
> - **✅ High Efficiency (`83.4%`):** Requires only `~0.43 N·m` (run) / `~0.66 N·m` (design) at the NEMA 23 motor (`120–200 RPM`), keeping generous pull-out margin on 24 V!

---

### Ranked Variants Summary (V2.1 Zero-CNC & Zero-Drill → Compact Legacy References)

| Rank | Folder | Architecture & Material | Max OD / Length / Mass | True System Cap. (Ideal / **With Clearance**) | Yield Torque | Eff. | Geometric Reversal @ 550 mm (Tight / Std) | Zero-CNC & Zero-Drill? | 74-Check + OCCT | When to Choose |
| :---: |---|---|---:|---:|---:|---:|---:|:---:|---|---|
| **#1 ★** | **[`01_BEST_V2_5x8_PA-CF/`](01_BEST_V2_5x8_PA-CF/)** | **V2.1 `5:1 × 8:1` · PA-CF (PA6-CF)** | **120.0 mm / 260 mm / ~3.35 kg** | **22.60 / `17.46 N·m`** *(S1 ref `20.35`)* | **80.6 N·m** | **83.4%** | **`4.55 / 5.68 mm`** *(0.04/0.05 rad)* | **✅ 100%** | **PASS (0E · 0/9,629 OCCT)** | **BEST OVERALL (V2.1):** سعة نظام حقيقية `17.46 N·m` بلا أي اختناق + صفر خراطة + صفر تخريم حديد (خوابير DIN 6885) + قطر `120.0 mm` |
| **#2** | **[`02_V2_5x8_PET-CF_annealed/`](02_V2_5x8_PET-CF_annealed/)** | **V2.1 `5:1 × 8:1` · PET-CF (annealed)** | 120.0 mm / 260 mm / ~3.53 kg | 20.41 / **`15.95 N·m`** *(S1 ref `18.23`)* | **80.6 N·m** | 83.4% | **`4.55 / 5.68 mm`** | **✅ 100%** | **PASS (0E · 0/9,629 OCCT)** | **ZERO MOISTURE & HIGH STIFFNESS:** ممتاز لو البيئة رطبة وعندك فرن تلدين (`Cap_clr = 15.95 N·m` > `14.5`) |
| **#3** | **[`03_HYBRID_COTS_5to1_Planetary_plus_8to1_V2/`](03_HYBRID_COTS_5to1_Planetary_plus_8to1_V2/)** | **Hybrid V2.1: COTS 5:1 Planetary + 8:1 PA-CF** | 120.0 mm / ~192 mm / ~2.95 kg | 22.60 / **`17.46 N·m`** | **80.6 N·m** | **~88.0%** | **~`4.1 / 5.2 mm`** | **✅ 100%** | **S2 PASS (0E)** | **SHORTEST & MOST EFFICIENT:** لو هتشتري كوكبي جاهز 5:1 وتطبع المرحلة التانية V2.1 بس (أقصر من 200 mm وكفاءة ~88%!) |
| **#4** | [`04_COMPACT_4x10_PA-CF/`](04_COMPACT_4x10_PA-CF/) | Legacy Compact `4:1 × 10:1` · PA-CF | 126.0 mm / 192 mm / 2.61 kg | 17.29 / `6.32 N·m` ⚠️ | 48.7 N·m | 83.1% | 9.9 mm | ❌ Lathe | 0E *(low `Cap_clr`)* | **أحمال خفيفة / طول قصير فقط** (`< 6 N·m` مستمر — يُفضل `#1 V2.1` لذراع الـ 5 كجم) |
| **#5** | [`05_COMPACT_4x10_PET-CF_annealed/`](05_COMPACT_4x10_PET-CF_annealed/) | Legacy Compact `4:1 × 10:1` · PET-CF | 126.0 mm / 192 mm / 2.75 kg | 15.62 / `5.53 N·m` ⚠️ | 40.6 N·m | 83.1% | 9.9 mm | ❌ Lathe | 0E *(low `Cap_clr`)* | مرجعي قصير فقط |
| **#6** | [`06_COMPACT_4x10_ABS-CF_reference/`](06_COMPACT_4x10_ABS-CF_reference/) | Legacy Compact `4:1 × 10:1` · ABS-CF | 126.0 mm / 192 mm / 2.55 kg | 12.03 / `4.30 N·m` ⚠️ | 30.6 N·m | 83.1% | 9.9 mm | ❌ Lathe | WARN | للنماذج الأولية الخفيفة فقط |

---

## Live Kinematics Previews — V2.1 `#1 ★ BEST CHOICE` (`5:1 × 8:1`)

| Stage 1 V2.1 (`5:1`, `Ø104 × 66 mm`, `t=17`, `6803-2RS`) | Stage 2 V2.1 (`8:1`, `Ø120 × 112 mm`, `t=40`, `6804-2RS` + `6808`) |
| :---: | :---: |
| ![Stage 1 V2.1 5:1 Animation](01_BEST_V2_5x8_PA-CF/stage1_5to1/motion.gif) | ![Stage 2 V2.1 8:1 Animation](01_BEST_V2_5x8_PA-CF/stage2_8to1/motion.gif) |

---

## Quick Links for `#1 ★ BEST CHOICE` (`01_BEST_V2_5x8_PA-CF/`)

- **★ Full Connected V2.1 SolidWorks Assemblies (`OD = 120.000 mm`, `0` OCCT overlaps):**
  - Option A (Recommended `Ø84 mm` Arm Flange): [`full_40to1_v2_flange84.step`](01_BEST_V2_5x8_PA-CF/full_40to1_v2_flange84.step)
  - Option B (Exact NEMA 23 Drop-In Keyed `Ø8 mm` Shaft): [`full_40to1_v2_nema23_8mm.step`](01_BEST_V2_5x8_PA-CF/full_40to1_v2_nema23_8mm.step)
- **★ Independent Verification Reports (`inspection/`):**
  - [`occt_static.txt`](01_BEST_V2_5x8_PA-CF/inspection/occt_static.txt) · [`stl_kinematics.txt`](01_BEST_V2_5x8_PA-CF/inspection/stl_kinematics.txt) · [`sensitivity.csv`](01_BEST_V2_5x8_PA-CF/inspection/sensitivity.csv) · [`ENGINEERING_V2.md`](ENGINEERING_V2.md)
- **★ Start Here — Calibration Fit Gauges (`fit/`) & 3 Uniform Disc Tiers (`options/`):**
  - [`fit/`](01_BEST_V2_5x8_PA-CF/fit/) · [`options/tight/`](01_BEST_V2_5x8_PA-CF/options/tight/) · [`options/loose/`](01_BEST_V2_5x8_PA-CF/options/loose/)
- **★ Zero-Support FDM Parts & Laser-Cut Bridge DXF:**
  - [`interstage_parts/`](01_BEST_V2_5x8_PA-CF/interstage_parts/) · [`output_pin_bridge_laser_5mm.dxf`](01_BEST_V2_5x8_PA-CF/stage2_8to1/dxf/output_pin_bridge_laser_5mm.dxf) · [`INTERSTAGE_ASSEMBLY_GUIDE.md`](INTERSTAGE_ASSEMBLY_GUIDE.md)
- **★ Per-Stage BOMs & Engineering PDFs:**
  - Stage 1: [`bom.csv`](01_BEST_V2_5x8_PA-CF/stage1_5to1/bom.csv) · [`report.pdf`](01_BEST_V2_5x8_PA-CF/stage1_5to1/report.pdf)
  - Stage 2: [`bom.csv`](01_BEST_V2_5x8_PA-CF/stage2_8to1/bom.csv) · [`report.pdf`](01_BEST_V2_5x8_PA-CF/stage2_8to1/report.pdf)
- **★ Reproducible CAD & Verification Scripts:** [`generate_40to1_design.py`](generate_40to1_design.py) · [`interstage_cad.py`](interstage_cad.py) · [`build_v2_release.py`](build_v2_release.py)
