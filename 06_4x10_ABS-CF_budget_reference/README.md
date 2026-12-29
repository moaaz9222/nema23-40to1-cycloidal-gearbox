# #6 (Budget Reference Only — Not Recommended for 22 N·m Continuous) — `4:1 × 10:1` in ABS-CF

**Rank #6 (Prototyping / Light-Duty Reference Only — للمرجعية والنماذج الأولية الخفيفة فقط)**

- **Why Ranked Last:** ABS-CF's lower allowable contact pressure (`35 MPa`) drops continuous rigid rating to **`12.03 N·m`** (below the `14.5 N·m` running torque, triggering `HERTZ_STRESS_RING` on both stages) and lowers momentary yield to **`30.6 N·m`**.
- **DM542 Current Cap (Mandatory if printed in ABS-CF):** **2.0 A max** (`29.9 N·m` output stall).
- **Use Case:** Fit-check prototyping before printing final load-bearing parts in **PA-CF (#1)** or **annealed PET-CF (#2)** (the STEP/STL geometry is identical!).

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
