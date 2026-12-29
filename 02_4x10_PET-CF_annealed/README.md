# #2 Runner-Up — `4:1 × 10:1` (40:1) in Annealed PET-CF

**Rank #2 (Best for Stiffness & Zero Moisture Absorption — الأعلى صلابة وثبات أبعاد)**

- **Architecture:** 2-Stage Inline Coaxial (`stage1_4to1/` + `stage2_10to1/`), 2 phased discs per stage, zero belts.
- **Envelope & Mass:** OD `120.0 mm`, Total Length `132.0 mm` (~`126 mm` shared bulkhead), Total Mass `2.75 kg`.
- **Torque:** Continuous rated `15.62 N·m` (rigid) / `5.53 N·m` (clearance-derated) · **Momentary Yield `40.6 N·m`** (`1.85×` the 22 N·m design torque).
- **DM542 Current Cap (Required):** **2.2 A** → `32.9 N·m` output stall (prevents `MOTOR_OVERLOADS_DRIVE` at 2.8 A stall).
- **Motion:** Efficiency `83.1%`, **Stiffness `3.24 N·m/′` (highest!)**, Backlash `61.9′` (`9.9 mm` at 550 mm arm tip), Reflected Inertia Ratio `10.88:1`.
- **Post-Processing:** Anneal printed discs flat at **100–110 °C for 4–6 hours** before final bearing press-fit.
- **74-Check Status:** Stage 1: `0 errors / 5 advisory warnings` · Stage 2: **`0 errors / 3 advisory warnings`**.

### Key Files
- **Stage 1 (`4:1`, NEMA 23 Ø8 mm):** [`assembly.step`](stage1_4to1/assembly.step) · [`assembly.3mf`](stage1_4to1/assembly.3mf) · [`bom.csv`](stage1_4to1/bom.csv) · [`report.pdf`](stage1_4to1/report.pdf)
- **Stage 2 (`10:1`, Output):** [`assembly.step`](stage2_10to1/assembly.step) · [`assembly.3mf`](stage2_10to1/assembly.3mf) · [`bom.csv`](stage2_10to1/bom.csv) · [`report.pdf`](stage2_10to1/report.pdf)

### Connected Full 2-Stage Assembly & Zero-Support Inter-Stage Parts
- **Full Connected SolidWorks Assembly (ONE STEP file):** [`full_40to1_assembly.step`](full_40to1_assembly.step) *(0.00 mm³ interference verified)*
- **3D-Printable Bellhousing Adapter (zero supports):** [`interstage_housing_adapter.stl`](interstage_parts/interstage_housing_adapter.stl) · [`.step`](interstage_parts/interstage_housing_adapter.step)
- **3D-Printable Split-Clamp Shaft Coupler (zero supports):** [`interstage_shaft_coupler.stl`](interstage_parts/interstage_shaft_coupler.stl) · [`.step`](interstage_parts/interstage_shaft_coupler.step)
- **3D-Printable NEMA 23 Drop-In Output Faceplate (zero supports — `57.2²`, `4× M5`, `Ø38` pilot, `608-2RS`):** [`nema23_output_faceplate.stl`](interstage_parts/nema23_output_faceplate.stl) · [`.step`](interstage_parts/nema23_output_faceplate.step)
- **3D-Printable NEMA-23-Style Ø8.0 mm Output Shaft Hub (zero supports):** [`output_8mm_shaft_adapter.stl`](interstage_parts/output_8mm_shaft_adapter.stl) · [`.step`](interstage_parts/output_8mm_shaft_adapter.step) + hardened steel shaft ref [`output_8mm_steel_shaft.step`](interstage_parts/output_8mm_steel_shaft.step) *(NEVER print the Ø8 mm shaft in plastic — see guide!)*
- **Step-by-Step Print & Assembly Guide:** [`../INTERSTAGE_ASSEMBLY_GUIDE.md`](../INTERSTAGE_ASSEMBLY_GUIDE.md)
