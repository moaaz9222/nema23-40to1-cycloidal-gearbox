# NEMA 23 — 40:1 Beltless Inline 3D-Printable Cycloidal Gearbox (All Ranked Variants)

> **Application:** Horizontal-axis robotic arm pitch joint — 5.0 kg uniform arm (550 mm), 13.49 N·m static gravity torque, **14.5 N·m running torque**, **22.0 N·m design torque (SF = 1.5)**, 3–5 RPM output.  
> **Motor & Driver:** Usongshine `23HS5628-8.0` (NEMA 23, **Ø8.0 mm shaft**, 1.26 N·m @ 2.8 A, 0.9 Ω, 2.5 mH) + 24 V DC + DM542 stepper driver.  
> **Generated & Verified With:** [`medinstech/cycloidgen`](https://github.com/medinstech/cycloidgen) v8.0.0 (all 74 engineering checks evaluated).

---

## 🏆 Best Choice & Ranking — الترتيب والاختيار الأفضل

![Connected 40:1 Assembly Preview](full_40to1_assembly_preview.png)

> ### ★ #1 BEST CHOICE (الاختيار الأفضل): [`01_BEST_4x10_PA-CF/`](01_BEST_4x10_PA-CF/)
> **Connected 2-Stage Inline `4:1 × 10:1 = 40:1` in PA-CF (PA6-CF) — Ready to Open in SolidWorks & 3D Print!**
> - **✅ Fully Connected Single Assembly:** [`01_BEST_4x10_PA-CF/full_40to1_assembly.step`](01_BEST_4x10_PA-CF/full_40to1_assembly.step) (Stage 1 + Bellhousing Adapter + Split-Clamp Coupler + Stage 2 + **NEMA 23 Drop-In Output Faceplate** `57.2² / 4×M5 / Ø38 Pilot / 608-2RS` + Hardened Ø8.0 mm D-Flat Shaft — **0.0000 mm³ interference verified in 3D OCCT**).
> - **✅ Zero-Support FDM Connection & NEMA 23 Output Parts:** [`interstage_housing_adapter.stl`](01_BEST_4x10_PA-CF/interstage_parts/interstage_housing_adapter.stl) · [`interstage_shaft_coupler.stl`](01_BEST_4x10_PA-CF/interstage_parts/interstage_shaft_coupler.stl) · [`nema23_output_faceplate.stl`](01_BEST_4x10_PA-CF/interstage_parts/nema23_output_faceplate.stl) · [`output_8mm_shaft_adapter.stl`](01_BEST_4x10_PA-CF/interstage_parts/output_8mm_shaft_adapter.stl) + [`output_8mm_steel_shaft.step`](01_BEST_4x10_PA-CF/interstage_parts/output_8mm_steel_shaft.step) (guide in [`INTERSTAGE_ASSEMBLY_GUIDE.md`](INTERSTAGE_ASSEMBLY_GUIDE.md)).
> - **✅ Fixed Socketed Output Carriers + Double-Supported Stage 2 Steel Dowels:** Replaced `cycloidgen`'s fused-pin `output_flange.stl` across all variants with precision **Ø8.05 mm through-sockets** accepting separate hardened **DIN 6325 steel dowels** (`6× Ø8×30` / `Ø8×35` Stage 1; `5× Ø8×60` Stage 2) + added a zero-support **Front Support Bridge** (`output_pin_bridge.stl`) recessed inside Stage 2's `input_end_plate.stl` — cutting Stage 2 socket stress **50×** (from `331 MPa` cantilever to `6.4 MPa` double-supported) with **0.000000 mm³ interference** across all 50 OCCT checks!
> - **0 errors across all 74 checks** on both stages (Stage 2 has only 3 advisory warnings).
> - **Highest continuous contact rating** among CF polymers (`17.29 N·m` rigid > 14.5 N·m run) + **48.7 N·m momentary yield torque** (`2.21×` the 22 N·m design load).
> - **Lowest all-cycloidal backlash** (`61.9′` / `9.9 mm` tip wobble at 550 mm) and **10.86:1** reflected inertia ratio.
> - **DM542 Current Cap:** Set to **2.2 A** → **32.9 N·m** output torque (`2.27×` running, safely below yield).

![Fixed Socketed Carrier and Stage 2 Front Support Bridge](carrier_bridge_fix_preview.png)

### Ranked Variants Summary (Best → Budget/Reference)

| Rank | Folder | Architecture & Material | OD / Length / Mass | Continuous Cap. Rigid / Clr | Momentary / Yield | DM542 Current Cap | Eff. | Stiffness | Backlash (′ / mm @ 550 mm) | 74-Check Status | When to Choose (امتى تختاره؟) |
| :---: |---|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| **#1 ★** | **[`01_BEST_4x10_PA-CF/`](01_BEST_4x10_PA-CF/)** | **4:1 × 10:1 · PA-CF (PA6-CF)** | **120 mm / 132 mm / 2.61 kg** | **17.29 / 6.32 N·m** | **48.7 N·m** | **2.2 A** *(passes even @ 2.8 A)* | **83.1%** | **2.99 N·m/′** | **61.9′ / 9.9 mm** | **PASS** (S1: 0E/5W · S2: **0E/3W**) | **BEST OVERALL (الأفضل عموماً):** أعلى سعة تلامس مستمرة + عزم خضوع ممتاز + أقل فضاوة في النسخ المطبوعة بالكامل |
| **#2** | **[`02_4x10_PET-CF_annealed/`](02_4x10_PET-CF_annealed/)** | **4:1 × 10:1 · PET-CF (annealed)** | 120 mm / 132 mm / 2.75 kg | 15.62 / 5.53 N·m | 40.6 N·m | **2.2 A** *(required fuse)* | 83.1% | **3.24 N·m/′** | 61.9′ / 9.9 mm | **PASS** (S1: 0E/5W · S2: **0E/3W**) | **BEST FOR STIFFNESS & HUMIDITY (الأعلى صلابة وثبات أبعاد):** صفر امتصاص رطوبة + أعلى صلابة (+8% عن PA-CF)؛ يحتاج تلدين حراري |
| **#3** | **[`03_5x8_PA-CF/`](03_5x8_PA-CF/)** | **5:1 × 8:1 · PA-CF (PA6-CF)** | 120 mm / 136 mm / 2.59 kg | 14.81 / 6.44 N·m | **66.1 N·m** | **2.2 A** *(passes even @ 2.8 A)* | **83.3%** | 2.78 N·m/′ | 67.3′ / 10.8 mm | **PASS** (S1: 0E/5W · S2: 0E/4W) | **BEST FOR SHOCK / CRASH LOADS (الأعلى تحملاً للصدمات):** عزم خضوع ضخم 66.1 N·m (3× عزم التصميم) لو الذراع معرض لخبطات قوية |
| **#4** | **[`04_5x8_PET-CF_annealed/`](04_5x8_PET-CF_annealed/)** | **5:1 × 8:1 · PET-CF (annealed)** | 120 mm / 136 mm / 2.74 kg | 13.38 / 5.54 N·m | 59.3 N·m | **2.2 A** *(passes even @ 2.8 A)* | 83.3% | 3.07 N·m/′ | 67.3′ / 10.8 mm | **PASS** (S1: 0E/5W · S2: 0E/4W) | **HIGH SHOCK + ZERO MOISTURE (صدمات عالية بدون رطوبة):** يجمع عزم خضوع 59.3 N·m مع ثبات أبعاد PET-CF الملدّن |
| **#5** | **[`05_HYBRID_COTS_5to1_Planetary_plus_8to1_PA-CF/`](05_HYBRID_COTS_5to1_Planetary_plus_8to1_PA-CF/)** | **COTS 5:1 Planetary + 8:1 PA-CF** | **120 mm / ~126 mm / ~2.18 kg** | 14.81 / 6.44 N·m | **66.1 N·m** | **2.2 A** | **~88.0%** | ~2.85 N·m/′ | **~58.4′ / 9.3 mm** | S2 **PASS** (0E/4W) | **LIGHTEST & MOST EFFICIENT HYBRID (الأخف والأعلى كفاءة):** ممتاز لو مستعد تشتري جيربوكس كوكبي جاهز 5:1 لـ NEMA 23 |
| **#6** | **[`06_4x10_ABS-CF_budget_reference/`](06_4x10_ABS-CF_budget_reference/)** | **4:1 × 10:1 · ABS-CF** | 120 mm / 132 mm / 2.55 kg | 12.03 / 4.30 N·m | 30.6 N·m | **2.0 A max** | 83.1% | 2.82 N·m/′ | 61.9′ / 9.9 mm | **WARN** (`HERTZ_STRESS_RING`) | **NOT RECOMMENDED FOR 22 N·m (للمرجعية فقط / أحمال خفيفة):** إجهاد التلامس يتعدى المسموح عند 14.5 N·m مستمر؛ للنماذج الأولية الخفيفة فقط |
| *Rejected* | *(Single-Stage 40:1 FDM — not exported)* | 40:1 Single-Stage (PET-CF) | 120 mm / 56 mm / 1.12 kg | 11.85 / 1.16 N·m | **14.5 N·m** | **FAIL** (1.0 A stalls) | 82.5% | 6.27 N·m/′ | 79.6′ / 12.7 mm | **FAIL** | **مرفوض هندسياً:** فشل في إجهاد التلامس، تركيز الحمل (10.2×)، الخضوع تحت حمل التشغيل، والفضاوة |

---

## Live Kinematics Previews

### Architecture 1 — `4:1 × 10:1` (Ranks #1 ★, #2, #6)
| Stage 1 (`4:1`, Ø110 × 56 mm, NEMA 23 Ø8 mm) | Stage 2 (`10:1`, Ø120 × 76 mm, Output) |
| :---: | :---: |
| ![Stage 1 4:1 Animation](01_BEST_4x10_PA-CF/stage1_4to1/motion.gif) | ![Stage 2 10:1 Animation](01_BEST_4x10_PA-CF/stage2_10to1/motion.gif) |

### Architecture 2 — `5:1 × 8:1` (Ranks #3, #4, #5 Hybrid)
| Stage 1 (`5:1`, Ø110 × 60 mm, NEMA 23 Ø8 mm) | Stage 2 (`8:1`, Ø120 × 76 mm, Output) |
| :---: | :---: |
| ![Stage 1 5:1 Animation](03_5x8_PA-CF/stage1_5to1/motion.gif) | ![Stage 2 8:1 Animation](03_5x8_PA-CF/stage2_8to1/motion.gif) |

---

## Quick Downloads for `#1 ★ BEST CHOICE` (`01_BEST_4x10_PA-CF/`)

- **★ Full Connected 2-Stage SolidWorks Assembly (ONE STEP file):** [`01_BEST_4x10_PA-CF/full_40to1_assembly.step`](01_BEST_4x10_PA-CF/full_40to1_assembly.step) *(Stage 1 + Adapter + Coupler + Stage 2 + **NEMA 23 Drop-In Output Faceplate** + 608-2RS + Ø8.0 mm D-Flat Shaft — `0.0000 mm³` interference verified)*
- **★ Zero-Support FDM Connection & NEMA 23 Output Parts (STEP + STL):** [`interstage_housing_adapter.stl`](01_BEST_4x10_PA-CF/interstage_parts/interstage_housing_adapter.stl) · [`interstage_shaft_coupler.stl`](01_BEST_4x10_PA-CF/interstage_parts/interstage_shaft_coupler.stl) · [`nema23_output_faceplate.stl`](01_BEST_4x10_PA-CF/interstage_parts/nema23_output_faceplate.stl) · [`output_8mm_shaft_adapter.stl`](01_BEST_4x10_PA-CF/interstage_parts/output_8mm_shaft_adapter.stl) · [`output_8mm_steel_shaft.step`](01_BEST_4x10_PA-CF/interstage_parts/output_8mm_steel_shaft.step) · [`INTERSTAGE_ASSEMBLY_GUIDE.md`](INTERSTAGE_ASSEMBLY_GUIDE.md)
- **Per-Stage SolidWorks STEP Assemblies:** [`stage1_4to1/assembly.step`](01_BEST_4x10_PA-CF/stage1_4to1/assembly.step) · [`stage2_10to1/assembly.step`](01_BEST_4x10_PA-CF/stage2_10to1/assembly.step) *(individual parts in `step/`)*
- **3D Printable Assemblies (3MF / STL):** [`stage1_4to1/assembly.3mf`](01_BEST_4x10_PA-CF/stage1_4to1/assembly.3mf) · [`stage2_10to1/assembly.3mf`](01_BEST_4x10_PA-CF/stage2_10to1/assembly.3mf) *(bed-oriented STLs in `stl/`)*
- **Bills of Materials (CSV):** [`stage1_4to1/bom.csv`](01_BEST_4x10_PA-CF/stage1_4to1/bom.csv) · [`stage2_10to1/bom.csv`](01_BEST_4x10_PA-CF/stage2_10to1/bom.csv)
- **Engineering Datasheets (PDF):** [`stage1_4to1/report.pdf`](01_BEST_4x10_PA-CF/stage1_4to1/report.pdf) · [`stage2_10to1/report.pdf`](01_BEST_4x10_PA-CF/stage2_10to1/report.pdf)
- **Full Engineering Report & Build Guide:** [`SUMMARY.md`](SUMMARY.md)
- **Reproducible Scripts:** [`generate_40to1_design.py`](generate_40to1_design.py) · [`interstage_cad.py`](interstage_cad.py)

Every 2-stage ranked folder (`01`, `02`, `03`, `04`, `06`) is **100% self-contained** with its own **`full_40to1_assembly.step`**, **`interstage_parts/` (STEP + zero-support STLs + NEMA 23 Drop-In Output Faceplate + Ø8.0 mm steel shaft)**, per-stage STEP/STL/3MF parts, DXF/SVG drawings, A3 PDF end-plate drawings, material-specific `bom.csv`, `report.pdf`, `report.json`, and `design_*.json`.
