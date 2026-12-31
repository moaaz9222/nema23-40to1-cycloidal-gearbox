# NEMA 23 — 40:1 Zero-Thin-Web · Zero-CNC · Zero-Drill 3D-Printable Inline Cycloidal Gearbox (V2.2 Release)

> **Application:** Horizontal-axis robotic arm pitch joint — 5.0 kg uniform arm (550 mm), `13.49 N·m` static gravity torque, **`14.5 N·m` running torque**, **`22.0 N·m` design torque (SF = 1.5)**, 3–5 RPM output.  
> **Motor & Driver:** Usongshine `23HS5628-8.0` (NEMA 23, **Ø8.0 mm shaft**, 1.26 N·m holding @ 2.8 A) + 24 V DC + DM542 stepper driver (`2.2 A` cap).  
> **Print Process:** FDM with **`0.6 mm` hardened nozzle** (**all 4 disc walls `≥ 2.15–2.75 mm`** = `3.6–4.6×` nozzle width, **zero supports**, **uniform `0.050 mm` true radial clearances**!).  
> **Verification:** `cycloidgen` v8.0.0 (**0 errors, 0 `THIN_WEB` warnings**) + **Exact OCCT Midplane Disc Wall Check ([`disc_walls.txt`](01_BEST_V2_5x8_PA-CF/inspection/disc_walls.txt))** + **Exhaustive OCCT All-Solids Interference Check (`0 / 9,785` & `0 / 9,798` pairs)** + **0.5° Exported-STL Kinematic Check (`PASS`)** + **Worst-Case Sensitivity Screen (`sensitivity.csv`)**.

---

## 🏆 V2.2 `#1 ★ BEST CHOICE` — [`01_BEST_V2_5x8_PA-CF/`](01_BEST_V2_5x8_PA-CF/)

![V2.2 Zero-Thin-Web Zero-Drill 40:1 Assembly, Unified Ø8 DIN 6885-A Keyed Core, Option A Flange, Option B NEMA 23 Face](full_40to1_assembly_preview.png)

> ### ★ #1 BEST CHOICE (V2.2 Zero-Thin-Web · Zero-CNC · Zero-Steel-Drilling): [`01_BEST_V2_5x8_PA-CF/`](01_BEST_V2_5x8_PA-CF/)
> **Connected 2-Stage Inline `5:1 × 8:1 = 40:1` in PA-CF (PA6-CF) — All Disc Webs `≥ 2.15–2.75 mm`, DIN 6892 Key-Only Capacity `3.66 N·m`, 100% Zero-CNC & Zero-Steel-Drilling, Strictly `Ø120.000 mm`!**
> - **✅ Zero Thin Disc Webs (`5×` Thicker Stage 2 Walls — Verified in OCCT [`disc_walls.txt`](01_BEST_V2_5x8_PA-CF/inspection/disc_walls.txt)):** Unifying cam bearings to **`6803-2RS` (`17×26×5`, 2 flush per Stage 2 disc)** raised Stage 2 outer disc walls from V2.1's unprintable `0.50 mm / 0.70 mm` to **`2.500 mm` (Disc 1)** and **`2.664 mm` (Disc 2)** (`inner_web = 2.750 mm`), and Stage 1 (`R = 40 mm`, `HK0808`) to **`2.300 mm` outer / `2.150 mm` inner** on both discs — **`0` `THIN_OUTER_WEB` warnings** across ALL 4 discs and ALL 3 tiers!
> - **✅ DIN 6892 Rounded-End Key Verification (Zero Clamp Dependency!):** All shafts use **true Form A rounded-end DIN 6885-A steel keys** in CAD & BOM. The inter-stage coupler key is upgraded to **`2×2×18 mm` DIN 6885-A** (`l_eff = 18 - 2 = 16.0 mm` per DIN 6892 → **`3.66 N·m` PA-CF bearing capacity from the key ALONE** = `1.89×` running `1.94 N·m` & **`1.24×` design `2.95 N·m` BEFORE M4 split-clamp friction**!).
> - **✅ True System Clearance-Derated Capacity `17.46 N·m` (Zero Torque Lost!):** Stage 1 (`t = 17 mm`) delivers `2.546 N·m` → **`19.02 N·m`** reflected to output (`> 17.46 N·m` Stage 2; **`+20.4%`** above `14.50 N·m` running load; `Cap_id = 22.60 N·m`, **`Yield = 58.8 N·m`** = `2.67×` design load!). Even `options/loose/` (`0.070 mm` rad) retains **`17.53 N·m`**.
> - **✅ Unified Off-the-Shelf Hardware (`Ø8` Pre-Keyed Shafts & `6803` Cam Bearings on BOTH Stages):** Stage 1 `Ø8×70 mm` (`2×2×32` cam key) + Stage 2 `Ø8×130 mm` (`2×2×80` cam key + `2×2×18` coupler key) + `2×` commercial **`0810` (`Ø8×Ø10×8 mm`) steel/bronze bushings** adapting Stage 2's `Ø8` shaft into `6000` (`10×26×8`) bearings + `$3` metal `Ø8→Ø8` rigid motor coupler. **ZERO CNC machining and ZERO holes drilled in any steel shaft!**
> - **✅ Strictly `Ø120.000 mm` Max OD & Exhaustive OCCT Proof:** **`0` interferences across `9,785` pairs** (Option A, `2,658` solids, `270.00 mm` long) and **`9,798` pairs** (Option B, `2,661` solids, `300.00 mm` long) + `0.5°` STL clearance check (`PASS` on all 3 uniform radial disc tiers).
> - **✅ Practical FDM Uniform Radial Clearances + Fit Kit (`fit/` & `options/`):** `tight` (`0.040 mm` rad → `4.66 mm` lost motion @ 550 mm), **default `standard`** (`0.050 mm` true radial everywhere → `5.82 mm` lost motion), `loose` (`0.070 mm` true radial everywhere → `8.16 mm` lost motion, `17.53 N·m`) — plus calibration bar testing `6803`/`6000`/`608`/`6801` bearings AND `Ø8 + 2×2` DIN 6885 keyed shafts!
> - **✅ Dual Interchangeable Output Ends (both included):**
>   - **Option A (Recommended):** Heavy-duty **`Ø84 mm` bolted arm flange** (`4× M6` on `Ø68 BCD`, `6× Ø4×12` steel shear pins on `Ø40 mm` `6808`-supported boss) + NEMA 23 front frame plate with **`10.0 mm` axial bracket gap** ([`full_40to1_v2_flange84.step`](01_BEST_V2_5x8_PA-CF/full_40to1_v2_flange84.step)).
>   - **Option B (NEMA 23 Drop-In):** Exact `57.2 × 57.2 mm` NEMA 23 output faceplate (`4× M5` captured nuts, `Ø38.0×2.0` pilot, `608-2RS` nose bearing, drill-free keyed `Ø8.0 mm` hardened steel shaft) ([`full_40to1_v2_nema23_8mm.step`](01_BEST_V2_5x8_PA-CF/full_40to1_v2_nema23_8mm.step)).
> - **✅ Socketed Carriers + Double-Supported Stage 2 Bridge (+ Laser DXF):** Separate DIN 6325 steel dowels (`6× Ø8×40` S1, `5× Ø8×90` S2) + recessed Stage 2 `output_pin_bridge.stl` + [`output_pin_bridge_laser_5mm.dxf`](01_BEST_V2_5x8_PA-CF/stage2_8to1/dxf/output_pin_bridge_laser_5mm.dxf) ready for 5 mm steel laser cutting.
> - **✅ High Efficiency (`83.2%`):** Requires only `~0.44 N·m` (run) / `~0.66 N·m` (design) at the NEMA 23 motor (`120–200 RPM`), keeping generous pull-out margin on 24 V!

---

### Ranked Variants Summary (V2.2 Zero-Thin-Web · Zero-CNC · Zero-Drill → Compact Legacy References)

| Rank | Folder | Architecture & Material | Max OD / Length / Mass *(Core Stages / Full Opt A)* | Min Disc Wall (S1 / S2) | True System Cap. (Ideal / **With Clearance**) | Yield Torque | Eff. | Lost Motion @ 550 mm (Tight / Std) | Zero-CNC & Zero-Drill? | 74-Check + OCCT | When to Choose |
| :---: |---|---|---:|---:|---:|---:|---:|---:|:---:|---|---|
| **#1 ★** | **[`01_BEST_V2_5x8_PA-CF/`](01_BEST_V2_5x8_PA-CF/)** | **V2.2 `5:1 × 8:1` · PA-CF (PA6-CF)** | **120.0 mm / 270 mm / `3.29 kg` *(~3.85 kg full)*** | **`2.15 / 2.50 mm`** | **22.60 / `17.46 N·m`** *(S1 ref `19.02`)* | **58.8 N·m** | **83.2%** | **`4.66 / 5.82 mm`** *(0.04/0.05 rad)* | **✅ 100%** | **PASS (0E · 0 WebW · 0/9,785 OCCT)** | **BEST OVERALL (V2.2):** جدران ديسكات سميكة `≥ 2.15–2.66 mm` + مفتاح كوبلر DIN 6885-A بقدرة `3.66 N·m` + سعة حقيقية `17.46 N·m` + صفر خراطة وتخريم |
| **#2** | **[`02_V2_5x8_PET-CF_annealed/`](02_V2_5x8_PET-CF_annealed/)** | **V2.2 `5:1 × 8:1` · PET-CF (annealed)** | 120.0 mm / 270 mm / `3.47 kg` *(~4.09 kg full)* | **`2.15 / 2.50 mm`** | 20.42 / **`15.95 N·m`** *(S1 ref `17.06`)* | **58.8 N·m** | 83.2% | **`4.66 / 5.82 mm`** | **✅ 100%** | **PASS (0E · 0 WebW · 0/9,785 OCCT)** | **ZERO MOISTURE & HIGH STIFFNESS:** ممتاز للبيئة الرطبة لو عندك فرن تلدين (`Cap_clr = 15.95 N·m` > `14.5`) |
| **#3** | **[`03_HYBRID_COTS_5to1_Planetary_plus_8to1_V2/`](03_HYBRID_COTS_5to1_Planetary_plus_8to1_V2/)** | **Hybrid V2.2: COTS 5:1 Planetary + 8:1 PA-CF** | 120.0 mm / ~202 mm / `2.37 kg` S2 *(~3.05 kg full)* | **`2.50 mm`** (S2) | 22.60 / **`17.46 N·m`** | **58.8 N·m** | **~88.0%** | **~`4.3 / 5.4 mm`** | **✅ 100%** | **S2 PASS (0E · 0 WebW)** | **SHORTEST, LIGHTEST & MOST EFFICIENT:** لو هتشتري كوكبي جاهز 5:1 وتطبع المرحلة التانية V2.2 بس (~202 mm و~3.05 kg وكفاءة ~88%!) |
| **#4** | [`04_COMPACT_4x10_PA-CF/`](04_COMPACT_4x10_PA-CF/) | Legacy Compact `4:1 × 10:1` · PA-CF | 126.0 mm / 192 mm / 2.61 kg | — | 17.29 / `6.32 N·m` ⚠️ | 48.7 N·m | 83.1% | 9.9 mm | ❌ Lathe | 0E *(low `Cap_clr`)* | **أحمال خفيفة / طول قصير فقط** (`< 6 N·m` مستمر — يُفضل `#1 V2.2` لذراع الـ 5 كجم) |
| **#5** | [`05_COMPACT_4x10_PET-CF_annealed/`](05_COMPACT_4x10_PET-CF_annealed/) | Legacy Compact `4:1 × 10:1` · PET-CF | 126.0 mm / 192 mm / 2.75 kg | — | 15.62 / `5.53 N·m` ⚠️ | 40.6 N·m | 83.1% | 9.9 mm | ❌ Lathe | 0E *(low `Cap_clr`)* | مرجعي قصير فقط |
| **#6** | [`06_COMPACT_4x10_ABS-CF_reference/`](06_COMPACT_4x10_ABS-CF_reference/) | Legacy Compact `4:1 × 10:1` · ABS-CF | 126.0 mm / 192 mm / 2.55 kg | — | 12.03 / `4.30 N·m` ⚠️ | 30.6 N·m | 83.1% | 9.9 mm | ❌ Lathe | WARN | للنماذج الأولية الخفيفة فقط |

---

## Live Kinematics Previews — V2.2 `#1 ★ BEST CHOICE` (`5:1 × 8:1`)

| Stage 1 V2.2 (`5:1`, `Ø104 × 66 mm`, `t=17`, `6803-2RS`, Webs `≥ 2.15 mm`) | Stage 2 V2.2 (`8:1`, `Ø120 × 112 mm`, `t=40`, `6803-2RS` + `6808`, Webs `≥ 2.50 mm`) |
| :---: | :---: |
| ![Stage 1 V2.2 5:1 Animation](01_BEST_V2_5x8_PA-CF/stage1_5to1/motion.gif) | ![Stage 2 V2.2 8:1 Animation](01_BEST_V2_5x8_PA-CF/stage2_8to1/motion.gif) |

---

## Quick Links for `#1 ★ BEST CHOICE` (`01_BEST_V2_5x8_PA-CF/`)

- **★ Full Connected V2.2 SolidWorks Assemblies (`OD = 120.000 mm`, `0` OCCT overlaps):**
  - Option A (Recommended `Ø84 mm` Arm Flange): [`full_40to1_v2_flange84.step`](01_BEST_V2_5x8_PA-CF/full_40to1_v2_flange84.step)
  - Option B (Exact NEMA 23 Drop-In Keyed `Ø8 mm` Shaft): [`full_40to1_v2_nema23_8mm.step`](01_BEST_V2_5x8_PA-CF/full_40to1_v2_nema23_8mm.step)
- **★ Independent Verification Reports (`inspection/`):**
  - [`disc_walls.txt`](01_BEST_V2_5x8_PA-CF/inspection/disc_walls.txt) · [`occt_static.txt`](01_BEST_V2_5x8_PA-CF/inspection/occt_static.txt) · [`stl_kinematics.txt`](01_BEST_V2_5x8_PA-CF/inspection/stl_kinematics.txt) · [`sensitivity.csv`](01_BEST_V2_5x8_PA-CF/inspection/sensitivity.csv) · [`ENGINEERING_V2.md`](ENGINEERING_V2.md)
- **★ Start Here — Calibration Fit Gauges (`fit/`) & 3 Uniform Disc Tiers (`options/`):**
  - [`fit/`](01_BEST_V2_5x8_PA-CF/fit/) · [`options/tight/`](01_BEST_V2_5x8_PA-CF/options/tight/) · [`options/loose/`](01_BEST_V2_5x8_PA-CF/options/loose/)
- **★ Zero-Support FDM Parts & Laser-Cut Bridge DXF:**
  - [`interstage_parts/`](01_BEST_V2_5x8_PA-CF/interstage_parts/) · [`output_pin_bridge_laser_5mm.dxf`](01_BEST_V2_5x8_PA-CF/stage2_8to1/dxf/output_pin_bridge_laser_5mm.dxf) · [`INTERSTAGE_ASSEMBLY_GUIDE.md`](INTERSTAGE_ASSEMBLY_GUIDE.md)
- **★ Per-Stage BOMs & Engineering PDFs:**
  - Stage 1: [`bom.csv`](01_BEST_V2_5x8_PA-CF/stage1_5to1/bom.csv) · [`report.pdf`](01_BEST_V2_5x8_PA-CF/stage1_5to1/report.pdf)
  - Stage 2: [`bom.csv`](01_BEST_V2_5x8_PA-CF/stage2_8to1/bom.csv) · [`report.pdf`](01_BEST_V2_5x8_PA-CF/stage2_8to1/report.pdf)
- **★ Reproducible CAD & Verification Scripts:** [`generate_40to1_design.py`](generate_40to1_design.py) · [`interstage_cad.py`](interstage_cad.py) · [`build_v2_release.py`](build_v2_release.py)
