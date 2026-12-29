# #3 — `5:1 × 8:1` (40:1) in PA-CF (PA6-CF)

**Rank #3 (Highest Momentary / Shock Torque — الأعلى تحملاً للصدمات)**

- **Architecture:** 2-Stage Inline Coaxial (`stage1_5to1/` + `stage2_8to1/`), 2 phased discs per stage, zero belts.
- **Envelope & Mass:** OD `120.0 mm` (S1 `110 mm` / S2 `120 mm`), Total Length `136.0 mm`, Total Mass `2.59 kg`.
- **Torque:** Continuous rated `14.81 N·m` (rigid) / `6.44 N·m` (clearance-derated) · **Momentary Yield `66.1 N·m`** (`3.0×` the 22 N·m design torque!).
- **DM542 Current Cap:** **2.2 A** recommended (`32.9 N·m` stall; also passes with huge margin even at full 2.8 A).
- **Motion:** Efficiency `83.3%`, Stiffness `2.78 N·m/′`, Backlash `67.3′` (`10.8 mm` at 550 mm arm tip), Reflected Inertia Ratio `10.82:1`.
- **74-Check Status:** Stage 1: `0 errors / 5 advisory warnings` · Stage 2: `0 errors / 4 advisory warnings`.

### Key Files
- **Stage 1 (`5:1`, NEMA 23 Ø8 mm):** [`assembly.step`](stage1_5to1/assembly.step) · [`assembly.3mf`](stage1_5to1/assembly.3mf) · [`bom.csv`](stage1_5to1/bom.csv) · [`report.pdf`](stage1_5to1/report.pdf)
- **Stage 2 (`8:1`, Output):** [`assembly.step`](stage2_8to1/assembly.step) · [`assembly.3mf`](stage2_8to1/assembly.3mf) · [`bom.csv`](stage2_8to1/bom.csv) · [`report.pdf`](stage2_8to1/report.pdf)

### Connected Full 2-Stage Assembly & Zero-Support Inter-Stage Parts
- **Full Connected SolidWorks Assembly (ONE STEP file):** [`full_40to1_assembly.step`](full_40to1_assembly.step) *(0.00 mm³ interference verified)*
- **3D-Printable Bellhousing Adapter (zero supports):** [`interstage_housing_adapter.stl`](interstage_parts/interstage_housing_adapter.stl) · [`.step`](interstage_parts/interstage_housing_adapter.step)
- **3D-Printable Split-Clamp Shaft Coupler (zero supports):** [`interstage_shaft_coupler.stl`](interstage_parts/interstage_shaft_coupler.stl) · [`.step`](interstage_parts/interstage_shaft_coupler.step)
- **3D-Printable NEMA 23 Drop-In Output Faceplate (zero supports — `57.2²`, `4× M5`, `Ø38` pilot, `608-2RS`):** [`nema23_output_faceplate.stl`](interstage_parts/nema23_output_faceplate.stl) · [`.step`](interstage_parts/nema23_output_faceplate.step)
- **3D-Printable NEMA-23-Style Ø8.0 mm Output Shaft Hub (zero supports):** [`output_8mm_shaft_adapter.stl`](interstage_parts/output_8mm_shaft_adapter.stl) · [`.step`](interstage_parts/output_8mm_shaft_adapter.step) + hardened steel shaft ref [`output_8mm_steel_shaft.step`](interstage_parts/output_8mm_steel_shaft.step) *(NEVER print the Ø8 mm shaft in plastic — see guide!)*
- **Step-by-Step Print & Assembly Guide:** [`../INTERSTAGE_ASSEMBLY_GUIDE.md`](../INTERSTAGE_ASSEMBLY_GUIDE.md)
