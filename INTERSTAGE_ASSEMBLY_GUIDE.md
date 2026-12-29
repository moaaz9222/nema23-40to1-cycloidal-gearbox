# Inter-Stage 3D-Printing & Assembly Guide — دليل طباعة وتجميع الربط بين المرحلتين

Every 2-stage variant (`01`, `02`, `03`, `04`, `06`) now includes **one complete connected SolidWorks assembly** (`full_40to1_assembly.step`) plus **three zero-support 3D-printable connection parts** and the **Ø8.0 mm hardened steel output shaft reference** inside `interstage_parts/`:

1. **`interstage_parts/interstage_housing_adapter.stl`** (`.step` also included) — **Ø126 × 24 mm coaxial bellhousing** linking Stage 1 (`Ø110 mm`, `R = 52 mm` bolt circle) to Stage 2 (`Ø120 mm`, `R = 57 mm` bolt circle rotated +30° so Stage 1 and Stage 2 bolts never collide).
2. **`interstage_parts/interstage_shaft_coupler.stl`** (`.step` also included) — **Ø48 × 22 mm split-clamp coaxial shaft coupler** linking Stage 1's Ø30 mm printed output hub directly to Stage 2's Ø12 mm steel D-flatted input shaft.
3. **`interstage_parts/output_8mm_shaft_adapter.stl`** (`.step` also included; also included in `#5` Hybrid) — **Ø52 × 20 mm NEMA-23-style Ø8.0 mm output shaft hub** (`~39 g`) clamping onto Stage 2's Ø32 mm output boss and giving you a **Ø8.0 mm motor-style output shaft** (`interstage_parts/output_8mm_steel_shaft.step`) for mounting the robotic arm.

> **100% Zero-Interference Verified:** All 16 pairwise 3D OCCT boolean checks (11 inter-stage + 5 output adapter/shaft checks) passed at **`0.0000 mm³` overlap**.

---

## 1. FDM Print Orientation & Settings (0.6 mm Hardened Nozzle — **ZERO SUPPORTS!**)

All three printed connection parts are already oriented flat on `Z = 0` in their `.stl` files with built-in **0.5 mm bed-edge chamfers** (anti elephant's foot) and **45° internal roofs/cones**:

| Part | Build Plate Orientation | Supports | Layer Height | Perimeters / Infill | Key Built-in FDM Features |
|---|---|---|---:|---:|---|
| **`interstage_housing_adapter.stl`** | `Z = 0` (Stage 2 face) **flat on bed**; captured M4 hex-nut pockets facing **UP** | **NONE (0%)** | 0.25 mm | 5–6 walls / 45% gyroid | 45° conical roofs above bottom counterbores; 45° arch roofs on the 2 side Allen-wrench windows; 0.5 mm bottom chamfer |
| **`interstage_shaft_coupler.stl`** | `Z = 0` (Ø12 mm D-bore end) **flat on bed**; Ø30 mm socket facing **UP** | **NONE (0%)** | 0.20–0.25 mm | **6 walls / 100% solid** *(small 37 g part!)* | Zero overhangs (step from Ø12→Ø30 faces UP); 0.20 mm radial fit clearance; drop-in captured M4 hex-nut slot for D-flat set screw |
| **`output_8mm_shaft_adapter.stl`** | `Z = 0` (outer Ø8 shaft face) **flat on bed**; Ø32 socket + 4× M4 nut pockets facing **UP** | **NONE (0%)** | 0.20–0.25 mm | **6 walls / 100% solid** *(small 39 g part!)* | Zero overhangs; 4× captured M4 hex-nut pockets on Ø24 BCD; Ø32.20 mm split-clamp + 4× radial Ø4 mm pin holes + Ø3.10 mm cross-pin bore |

---

## 2. Extra Fasteners Needed for the Connected 2-Stage Assembly

Compared to the standalone per-stage BOMs, connecting the two stages simply upgrades the tie-bolt lengths and adds 5 small M4 coupler fasteners:

| Fastener | Qty | Where It Goes |
|---|---:|---|
| **M4 × 80 SHCS** *(for `4:1 × 10:1`)* or **M4 × 85 SHCS** *(for `5:1 × 8:1`)* + 6× M4 hex nuts | 6 | Replaces Stage 1's M4×65 tie bolts: heads seat inside adapter's bottom Ø8.4 counterbores (`Z = 5..9 mm`), shafts run up through adapter + Stage 1 to Stage 1's input face nuts |
| **M4 × 100 SHCS** + 6× M4 hex nuts | 6 | Replaces Stage 2's M4×90 tie bolts: runs from Stage 2's output plate up through Stage 2 into the **6 captured M4 hex-nut pockets** on the adapter's top face (`Z = 19.5..24 mm`, locked in by Stage 1's output plate!) |
| **M4 × 25 SHCS** + 2× M4 hex nuts | 2 | Tangential split-clamp pinching bolts on `interstage_shaft_coupler` (one clamps Ø30 Stage 1 boss, one clamps Ø12 Stage 2 shaft) |
| **M4 × 12 SHCS / Set Screw** + 1× M4 hex nut | 1 | Radial anti-backlash set screw pressing directly onto Stage 2's Ø12 mm steel shaft D-flat (threads into captured M4 nut in drop-in slot) |
| **M4 × 8 SHCS / Set Screws** *(optional positive lock)* | 2 | Radial locking screws into shallow 1.5 mm dimples drilled on Stage 1's Ø30 mm PA-CF output hub (eliminates any chance of slip under peak stall) |
| **Ø3 × 16 m6 steel dowel pins** *(extra alignment)* | 4 | 2× between Stage 1 output plate & adapter (`R = 52`, `15° / -105°`), 2× between Stage 2 input plate & adapter (`R = 57`, `45° / -75°`) |

---

## 3. Step-by-Step Assembly Order (خطوات التجميع بالترتيب الصحيح)

1. **Drop in Stage 2's 6× M4 hex nuts** into the 6 hex pockets on the **top face** (`Z = 24 mm`) of `interstage_housing_adapter`.
2. **Bolt Stage 1 onto the adapter FIRST:**
   - Insert the 2× Ø3 mm alignment dowels into the adapter's top face (`R = 52 mm`).
   - Drop 6× **M4 × 80** (or M4×85 for 5:1) SHCS up through the adapter's bottom counterbores (`R = 52 mm`) and assemble Stage 1 on top, tightening the 6× M4 nuts on Stage 1's NEMA 23 input face. *(Stage 1's output plate now permanently traps Stage 2's 6× M4 nuts inside their pockets!)*
3. **Pre-load the shaft coupler:**
   - Drop the 3× M4 hex nuts into `interstage_shaft_coupler` (2 in the tangential clamp pockets + 1 in the radial D-flat nut slot) and start the 3× M4 screws loosely.
   - Slide the coupler's **Ø30 mm top socket** onto Stage 1's Ø30 mm output boss (leaving ~1.0 mm axial gap to Stage 1's end plate), and lightly snug the upper M4×25 clamp bolt (plus optional 2× radial M4×8 locking screws into dimples on the Ø30 boss).
4. **Mate Stage 2 coaxially:**
   - Rotate Stage 2 **+30°** relative to Stage 1 so Stage 2's Ø12 mm steel shaft D-flat slides smoothly into the coupler's Ø12 mm D-bore and Stage 2's 2× Ø3 mm dowels engage the adapter's bottom face (`R = 57 mm`).
   - Insert 6× **M4 × 100** SHCS from Stage 2's output end plate all the way into the adapter's 6 captured M4 hex nuts and torque evenly in a star pattern.
5. **Final Coupler Lock-Down via Side Windows:**
   - Rotate the NEMA 23 motor shaft slowly until the coupler's lower **M4×25 clamp bolt** and **M4×12 D-flat set screw** align with the **2 side Allen-wrench access windows** (`135° / 315°`) in the adapter wall.
   - Insert a 3 mm hex key through the window and tighten both screws firmly (use blue Loctite 243 on the D-flat set screw).
6. **Verify smooth hand-rotation** at the NEMA 23 shaft before mounting the motor (`4× M5×16` + `4× M5` captured hex nuts) and setting the **DM542 driver to 2.2 A**!

---

## 4. NEMA-23-Style Ø8.0 mm Output Shaft Hub (`output_8mm_shaft_adapter.stl`)

To connect Stage 2's Ø32 mm printed output boss to a robotic arm expecting a **NEMA-23-style Ø8.0 mm shaft** (`24 mm` protruding with a `0.5 mm` D-flat), use `interstage_parts/output_8mm_shaft_adapter.stl` + a **hardened steel Ø8.0 mm shaft**.

> [!CAUTION]
> **CRITICAL TORSIONAL STRESS WARNING — NEVER 3D-PRINT THE Ø8.0 mm SHAFT!**
>
> For a solid Ø8.0 mm round shaft, torsional shear stress is $\tau = \frac{16 T}{\pi d^3}$:
> - **Running load (`14.5 N·m`):** $\tau = 144.2\text{ MPa}$
> - **Design load (`22.0 N·m`, SF = 1.5):** $\tau = 218.8\text{ MPa}$
> - **2.2 A DM542 stall (`32.9 N·m`):** $\tau = 327.3\text{ MPa}$
>
> - **PA-CF / PET-CF plastic ($\tau_y \approx 38\text{–}40\text{ MPa}$):** Will snap immediately at **~4 N·m**!
> - **Mild / 304 stainless steel ($\tau_y \approx 144\text{ MPa}$):** Yields right at running torque!
> - **REQUIRED:** Use a **Hardened Alloy Steel Ø8.0 mm shaft** — either **4140 quenched & tempered steel** ($\tau_y \approx 520\text{ MPa}$) or a standard **100Cr6 / SUJ2 hardened linear motion rod / dowel pin** ($\tau_y \approx 920\text{ MPa}$, HRC 60+, cheap and widely available for 3D printers!).
> - *Tip:* If your robotic arm hub is not strictly locked to Ø8.0 mm, stepping up to a **Ø12.0 mm steel output shaft** reduces shear stress by **$3.38\times$** (`64.8 MPa` @ 22 N·m).

### Mounting Stage 2 Boss → `output_8mm_shaft_adapter` (58+ N·m capacity)
1. **Slide the Ø32.20 mm split-clamp socket** over Stage 2's Ø32 mm PA-CF output boss (leaving ~1.0 mm axial clearance to Stage 2's output plate) and tighten the tangential **M4 × 25 SHCS + M4 nut**.
2. **Positive Radial Pinning (Mandatory for 22 N·m):** Use the adapter's **4× Ø4.0 mm radial holes** (`45°, 135°, 225°, 315°`) as a drill guide to drill 4 mm deep into Stage 2's Ø32 mm boss wall (avoiding the internal bearing race!), then drive in **4× Ø4 × 10 mm steel dowel pins** or **M4 × 10 steel set screws / SHCS** with Loctite 243.

### Two Ways to Mount the Hardened Ø8.0 mm Steel Output Shaft
The adapter supports **both** mechanical options out of the box (zero supports required when printed flat on `Z = 0`):

- **Option A (RECOMMENDED — Steel-on-Steel Flange Coupling):**
  - Drop **4× M4 hex nuts** into the 4 built-in captured hex pockets on the inner floor (`Ø24.0 mm` BCD) *before* sliding the adapter onto Stage 2's Ø32 mm boss.
  - Bolt a standard commercial **Ø8 mm hardened-steel flanged shaft coupler** (Ø32 mm outer flange, 4× M4 on Ø24 BCD — ~$2–$3) directly onto the adapter's outer face (`4× M4 × 12 SHCS`), and clamp your hardened Ø8.0 mm steel shaft inside the steel coupler. This keeps all high-stress Ø8 mm contact **steel-on-steel**.
- **Option B (Direct Hardened Ø8 mm Rod + Cross-Pin):**
  - Slide a **36 mm long hardened Ø8.0 mm steel rod** (`12 mm` embedded + `24 mm` protruding, with a `0.5 mm` D-flat ground on the outer `20 mm`, matching `output_8mm_steel_shaft.step`) into the adapter's center Ø8.10 mm bore.
  - Cross-drill the rod (or buy a pre-drilled Ø8 shaft / EDM-drill a hardened rod) and press a **Ø3 × 36 mm hardened steel dowel pin** (DIN 6325) straight through the adapter's Ø3.10 mm cross-pin bore (`Z = 6 mm` from outer face) to lock the shaft positively inside the Ø52 mm PA-CF hub.

