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
