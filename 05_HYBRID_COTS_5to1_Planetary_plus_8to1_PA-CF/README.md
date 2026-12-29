# Option #5 (Hybrid): COTS 5:1 NEMA 23 Planetary + 3D-Printed 8:1 Cycloidal Stage 2

This folder provides the **8:1 dual-disc cycloidal output stage (`stage2_8to1/`)** sized to bolt inline behind a commercial off-the-shelf (COTS) **5:1 NEMA 23 planetary gearbox** for a **40:1 total ratio** with **zero belts**.

## Why Consider This Hybrid Variant?
- **Lightest total package:** ~**2.18 kg** (≈ 0.55 kg COTS 5:1 planetary + 1.63 kg 3D-printed 8:1 cycloidal Stage 2).
- **Shortest total length:** ~**126 mm** (~50 mm planetary + 76 mm Stage 2).
- **Highest overall efficiency:** ~**88%** (~94% planetary × 93.6% Stage 2).
- **Lowest backlash:** ~**58.4 arcmin** (~9.3 mm wobble at 550 mm arm tip, assuming a 15–20′ COTS planetary).
- **Massive shock torque margin:** **66.1 N·m** yield torque on Stage 2 (3.0× the 22 N·m design load).
- **Trade-off (why ranked #5):** Requires purchasing a COTS 5:1 NEMA 23 planetary gearbox (approx. \$35–\$60) rather than being 100% 3D-printable.

## Recommended COTS Stage 1 Specs
- **Frame:** NEMA 23 (57 mm / 60 mm flange) with **Ø8.0 mm input bore** (to fit the Usongshine `23HS5628-8.0` directly).
- **Ratio:** `5:1` single-stage planetary.
- **Rated Torque:** ≥ 10 N·m (actual Stage 1 running torque is only ~1.95 N·m; stall torque @ 2.2 A DM542 is ~4.65 N·m).
- **Output Shaft:** Ø12 mm or Ø14 mm keyed shaft → couple coaxially to Stage 2's **Ø12 mm steel eccentric input shaft** (`stage2_8to1/step/eccentric_shaft.step`) using a rigid zero-backlash clamping coupler (e.g., Ø12–Ø14 mm or Ø12–Ø12 mm steel clamping sleeve).
- **Housing Adapter Plate:** Print or machine a 10–12 mm stepped adapter ring bolting the 60 mm planetary flange (`4× M5`) to Stage 2's Ø120 mm input end plate (`6× M4` on Ø114 BCD).

## NEMA-23-Style Ø8.0 mm Output Shaft Hub
- **3D-Printable NEMA 23 Drop-In Output Faceplate (zero supports — `57.2²`, `4× M5`, `Ø38` pilot, `608-2RS`):** [`nema23_output_faceplate.stl`](interstage_parts/nema23_output_faceplate.stl) · [`.step`](interstage_parts/nema23_output_faceplate.step)
- **3D-Printable Output Adapter (zero supports):** [`output_8mm_shaft_adapter.stl`](interstage_parts/output_8mm_shaft_adapter.stl) · [`.step`](interstage_parts/output_8mm_shaft_adapter.step)
- **Hardened Steel Ø8.0 mm Output Shaft Reference:** [`output_8mm_steel_shaft.step`](interstage_parts/output_8mm_steel_shaft.step)
- **Print & Steel-Shaft Safety Guide:** [`../INTERSTAGE_ASSEMBLY_GUIDE.md`](../INTERSTAGE_ASSEMBLY_GUIDE.md)
