# Inter-Stage 3D-Printing & Assembly Guide — دليل طباعة وتجميع الربط بين المرحلتين

Every 2-stage variant (`01`, `02`, `03`, `04`, `06`) now includes **one complete connected SolidWorks assembly** (`full_40to1_assembly.step`) plus **four zero-support 3D-printable connection/output parts** and the **Ø8.0 mm hardened steel output shaft reference** inside `interstage_parts/`:

1. **`interstage_parts/interstage_housing_adapter.stl`** (`.step` also included) — **Ø126 × 24 mm coaxial bellhousing** linking Stage 1 (`Ø110 mm`, `R = 52 mm` bolt circle) to Stage 2 (`Ø120 mm`, `R = 57 mm` bolt circle rotated +30° so Stage 1 and Stage 2 bolts never collide).
2. **`interstage_parts/interstage_shaft_coupler.stl`** (`.step` also included) — **Ø48 × 22 mm split-clamp coaxial shaft coupler** linking Stage 1's Ø30 mm printed output hub directly to Stage 2's Ø12 mm steel D-flatted input shaft.
3. **`interstage_parts/nema23_output_faceplate.stl`** (`.step` also included; also in `#5` Hybrid) — **NEMA 23 Drop-In Output Faceplate** (`Ø120 mm` base → `57.2 × 57.2 mm` NEMA 23 square nose, `4× M5` on `47.14 × 47.14 mm` square with captured M5 hex-nut slots, `Ø38.0 × 2.0 mm` centering pilot spigot, and built-in **`608-2RS` nose bearing seat**). Bolts directly onto the robot's existing NEMA 23 motor bracket!
4. **`interstage_parts/output_8mm_shaft_adapter.stl`** (`.step` also included; also in `#5` Hybrid) — Compact **Ø44 × 16 mm internal drive hub** (`~20 g`) rotating inside the NEMA 23 faceplate cavity, coupling Stage 2's Ø32 mm boss to the **Ø8.0 mm hardened steel output shaft** (`interstage_parts/output_8mm_steel_shaft.step`).

> **100% Zero-Interference Verified:** All 28 pairwise 3D OCCT boolean checks (11 inter-stage + 17 NEMA 23 faceplate/bearing/hub/shaft/COTS-flange checks) passed at **`0.0000 mm³` overlap**.

---

## 1. FDM Print Orientation & Settings (0.6 mm Hardened Nozzle — **ZERO SUPPORTS!**)

All four printed parts are already oriented flat on `Z = 0` in their `.stl` files with built-in **0.5 mm bed-edge chamfers** (anti elephant's foot) and **45° internal roofs/cones**:

| Part | Build Plate Orientation | Supports | Layer Height | Perimeters / Infill | Key Built-in FDM Features |
|---|---|---|---:|---:|---|
| **`interstage_housing_adapter.stl`** | `Z = 0` (Stage 2 face) **flat on bed**; captured M4 hex-nut pockets facing **UP** | **NONE (0%)** | 0.25 mm | 5–6 walls / 45% gyroid | 45° conical roofs above bottom counterbores; 45° arch roofs on the 2 side Allen-wrench windows; 0.5 mm bottom chamfer |
| **`interstage_shaft_coupler.stl`** | `Z = 0` (Ø12 mm D-bore end) **flat on bed**; Ø30 mm socket facing **UP** | **NONE (0%)** | 0.20–0.25 mm | **6 walls / 100% solid** *(small 37 g part!)* | Zero overhangs (step from Ø12→Ø30 faces UP); 0.20 mm radial fit clearance; drop-in captured M4 hex-nut slot for D-flat set screw |
| **`nema23_output_faceplate.stl`** | `Z = 0` (Ø120 mm Stage 2 base flange) **flat on bed**; `57.2²` NEMA 23 nose + `Ø38` pilot facing **UP** | **NONE (0%)** | 0.25 mm | 5–6 walls / 45% gyroid *(~125–150 g)* | Internal 45° self-supporting conical cavity; 45° structural outer gusset; 4× side-entry captured M5 nut slots with 45° roof bevels; top-open `608-2RS` seat |
| **`output_8mm_shaft_adapter.stl`** | `Z = 0` (outer Ø8 shaft face) **flat on bed**; Ø32 socket + 4× M4 nut pockets facing **UP** | **NONE (0%)** | 0.20–0.25 mm | **6 walls / 100% solid** *(small 20 g part!)* | Zero overhangs; 4× captured M4 hex-nut pockets on Ø24 BCD; Ø32.20 mm socket + 4× radial Ø4 mm drive-pin holes + Ø3.10 mm cross-pin bore |

---

## 2. Extra Fasteners & Hardware Needed for the Connected 2-Stage + NEMA 23 Drop-In Assembly

Compared to the standalone per-stage BOMs, connecting the two stages + adding the NEMA 23 drop-in front face simply upgrades the tie-bolt lengths and adds standard metric hardware:

| Fastener / Hardware | Qty | Where It Goes |
|---|---:|---|
| **M4 × 80 SHCS** *(for `4:1 × 10:1`)* or **M4 × 85 SHCS** *(for `5:1 × 8:1`)* + 6× M4 hex nuts | 6 | Replaces Stage 1's M4×65 tie bolts: heads seat inside adapter's bottom Ø8.4 counterbores (`Z = 5..9 mm`), shafts run up through adapter + Stage 1 to Stage 1's input face nuts |
| **M4 × 110 SHCS** + 6× M4 hex nuts *(for `#5` Hybrid without inter-stage adapter: use `M4 × 100`)* | 6 | Replaces Stage 2's M4×90 tie bolts: heads seat cleanly on `nema23_output_faceplate`'s Ø120 base flange (`Z = -86.5 mm`), shafts run up through faceplate + Stage 2 into the **6 captured M4 hex-nut pockets** on the adapter's top face (`Z = +19.5..+22.7 mm`, tips stop at `+23.5 mm`, `0.5 mm` clear of Stage 1!) |
| **M4 × 25 SHCS** + 2× M4 hex nuts | 2 | Tangential split-clamp pinching bolts on `interstage_shaft_coupler` (one clamps Ø30 Stage 1 boss, one clamps Ø12 Stage 2 shaft) |
| **M4 × 12 SHCS / Set Screw** + 1× M4 hex nut | 1 | Radial anti-backlash set screw pressing directly onto Stage 2's Ø12 mm steel shaft D-flat (threads into captured M4 nut in drop-in slot) |
| **M4 × 8 SHCS / Set Screws** *(optional positive lock)* | 2 | Radial locking screws into shallow 1.5 mm dimples drilled on Stage 1's Ø30 mm PA-CF output hub |
| **Ø3 × 16 m6 steel dowel pins** *(extra alignment)* | 6 | 2× Stage 1 ↔ adapter (`R = 52`), 2× adapter ↔ Stage 2 (`R = 57`), 2× Stage 2 ↔ `nema23_output_faceplate` (`R = 57`) |
| **`608-2RS` ball bearing** (`Ø8 × Ø22 × 7 mm`) | 1 | Press-fits right into the front of `nema23_output_faceplate` inside the Ø38.0 mm NEMA 23 pilot spigot |
| **M5 hex nuts** + robot's existing **M5 × 16..20 SHCS** | 4 | Slide into the 4 side-entry captured M5 nut slots on `nema23_output_faceplate` (`47.14 × 47.14 mm` NEMA 23 pattern) to bolt straight onto the robot's existing motor mount |
| **Hardened Ø8.0 mm steel shaft** (`49 mm` long, `100Cr6`/`4140`, D-flat on outer `18 mm`) | 1 | Output shaft protruding `22.0 mm` past the NEMA 23 face (`20.0 mm` past pilot — exact `23HS5628-8.0` match!) |
| **Ø4 × 10 mm steel dowel pins** *(or M4×10 steel set screws)* | 4 | Positive radial drive pins locking `output_8mm_shaft_adapter` onto Stage 2's Ø32 mm boss (`60+ N·m` capacity) |

---

## 3. Step-by-Step Assembly Order (خطوات التجميع بالترتيب الصحيح)

1. **Drop in Stage 2's 6× M4 hex nuts** into the 6 hex pockets on the **top face** (`Z = 24 mm`) of `interstage_housing_adapter`.
2. **Bolt Stage 1 onto the adapter FIRST:**
   - Insert 2× Ø3 mm alignment dowels into the adapter's top face (`R = 52 mm`).
   - Drop 6× **M4 × 80** (or M4×85 for 5:1) SHCS up through the adapter's bottom counterbores (`R = 52 mm`) and assemble Stage 1 on top, tightening the 6× M4 nuts on Stage 1's NEMA 23 input face. *(Stage 1's output plate permanently traps Stage 2's 6× M4 nuts inside their pockets!)*
3. **Pre-load the inter-stage shaft coupler:**
   - Drop the 3× M4 hex nuts into `interstage_shaft_coupler` and start the 3× M4 screws loosely.
   - Slide the coupler's **Ø30 mm top socket** onto Stage 1's Ø30 mm output boss (leaving ~1.0 mm axial gap to Stage 1's end plate), and lightly snug the upper M4×25 clamp bolt.
4. **Mount the internal Ø8 mm output hub (`output_8mm_shaft_adapter`) onto Stage 2 FIRST (before closing the faceplate):**
   - If using **Option A** (recommended Ø8 mm steel flanged coupler): drop **4× M4 hex nuts** into the 4 inner floor pockets (`Ø24 BCD`) first, bolt the commercial Ø8 mm steel flanged coupler onto the outer face (`4× M4×12`), and clamp the hardened Ø8.0 × 49 mm steel shaft inside it.
   - If using **Option B** (direct hardened Ø8 rod + cross-pin): insert the hardened Ø8.0 × 49 mm steel shaft (`8 mm` embedded, `41 mm` extending out toward the faceplate/arm) and press a **Ø3 × 36 mm hardened dowel pin** through the cross-pin bore.
   - Slide `output_8mm_shaft_adapter` onto Stage 2's Ø32 mm boss (leaving ~1.0 mm gap to Stage 2's output plate), drill `4 mm` deep through its **4× Ø4.0 mm radial holes** into Stage 2's Ø32 boss wall, and drive in **4× Ø4 × 10 mm steel dowel pins** (or M4×10 set screws with Loctite 243).
5. **Close the NEMA 23 Drop-In Faceplate & Mate Stage 2 Coaxially:**
   - Press the **`608-2RS` ball bearing** into the front pocket of `nema23_output_faceplate` and slide **4× M5 hex nuts** into the 4 side-entry NEMA 23 nut slots.
   - Slide `nema23_output_faceplate` smoothly over the protruding hardened Ø8.0 mm steel shaft (engaging the `608-2RS` bearing and 2× Ø3 mm dowels on Stage 2's output plate).
   - Rotate Stage 2 **+30°** relative to Stage 1 so Stage 2's Ø12 mm steel shaft D-flat slides into `interstage_shaft_coupler` and Stage 2's 2× Ø3 mm dowels engage the adapter.
   - Insert **6× M4 × 110 SHCS** from the faceplate's Ø120 base flange all the way through Stage 2 into the inter-stage adapter's 6 captured M4 hex nuts and torque evenly in a star pattern.
6. **Final Inter-Stage Coupler Lock-Down via Side Windows:**
   - Rotate the NEMA 23 input shaft slowly until `interstage_shaft_coupler`'s lower **M4×25 clamp bolt** and **M4×12 D-flat set screw** align with the **2 side Allen-wrench access windows** (`135° / 315°`) in `interstage_housing_adapter`, and tighten firmly (blue Loctite 243).
7. **Bolt Directly Onto the Robot!**
   - Drop the **`Ø38.0 × 2.0 mm` pilot spigot** into your robot's existing NEMA 23 motor bracket bore, tighten the **4× M5 bolts** (`47.14 × 47.14 mm` pattern), mount your robotic arm onto the **`22 mm` protruding Ø8.0 mm D-flat steel shaft**, and set the **DM542 driver to 2.2 A**!

---

## 4. Critical Torsional Safety Warning for the Ø8.0 mm Output Shaft

> [!CAUTION]
> **NEVER 3D-PRINT THE Ø8.0 mm OUTPUT SHAFT!**
>
> For a solid Ø8.0 mm round shaft, torsional shear stress is $\tau = \frac{16 T}{\pi d^3}$:
> - **Running load (`14.5 N·m`):** $\tau = 144.2\text{ MPa}$
> - **Design load (`22.0 N·m`, SF = 1.5):** $\tau = 218.8\text{ MPa}$
> - **2.2 A DM542 stall (`32.9 N·m`):** $\tau = 327.3\text{ MPa}$
>
> - **PA-CF / PET-CF plastic ($\tau_y \approx 38\text{–}40\text{ MPa}$):** Will snap immediately at **~4 N·m**!
> - **Mild / 304 stainless steel ($\tau_y \approx 144\text{ MPa}$):** Yields right at running torque!
> - **REQUIRED:** Use a **Hardened Alloy Steel Ø8.0 mm × 49 mm shaft** — either **4140 quenched & tempered steel** ($\tau_y \approx 520\text{ MPa}$) or a standard **100Cr6 / SUJ2 hardened linear motion rod** ($\tau_y \approx 920\text{ MPa}$, HRC 60+, cheap and widely available for 3D printers!).
> - *Tip:* If your robotic arm hub is not strictly locked to Ø8.0 mm, stepping up to a **Ø12.0 mm steel output shaft** reduces shear stress by **$3.38\times$** (`64.8 MPa` @ 22 N·m).

---

## 5. Fixed Socketed Output Carriers & Stage 2 Front Support Bridge (Zero Supports!)

All variants (`01`..`06`) have been upgraded to fix `cycloidgen`'s upstream single-solid carrier export (where output pins were fused into `output_flange.stl`):

- **`stage*/stl/output_flange.stl`** (`.step` updated too): All fused plastic pins removed and replaced with precision **Ø8.05 mm through-sockets** (`6×` on Stage 1, `5×` on Stage 2). Prints flat on `Z = 0` (carrier face down, hub boss up) with **ZERO supports**.
- **`stage*/step/output_steel_pins.step`**: Separate hardened **DIN 6325 / ISO 8734 m6 steel dowel pins** (`6× Ø8 × 30 mm` for `4:1`, `6× Ø8 × 35 mm` for `5:1`, **`5× Ø8 × 60 mm`** for Stage 2 `10:1` & `8:1`).
- **`stage2_*/stl/output_pin_bridge.stl`** + recessed **`stage2_*/stl/input_end_plate.stl`**: Stage 2's `input_end_plate` has a zero-support `5.5 mm` deep annular pocket (`Ø34..Ø74 mm`, prints outer face down with pocket facing UP) housing a `4.8 mm` thick PA-CF **Front Support Bridge** (`~17 g`, print 100% solid). Both ends of all 5 Stage 2 steel dowels are now supported (`5.5 mm` in carrier + `4.2 mm` in bridge) and captured axially between the end plates, cutting PA-CF socket bearing stress **50×** (from `331 MPa` cantilever down to **`6.4 MPa`**) with **0.000000 mm³ overlap** across all 50 OCCT checks!


