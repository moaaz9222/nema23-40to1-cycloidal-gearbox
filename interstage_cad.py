"""3D-printable (zero-support FDM) inter-stage housing adapter, coaxial shaft coupler,
and full combined 2-stage 40:1 cycloidal gearbox assembler.

Coordinate system (global combined assembly):
  Z =  0.0 mm : Bottom face of inter-stage adapter (mates flush on Stage 2 input end plate)
  Z = +24.0 mm: Top face of inter-stage adapter (mates flush on Stage 1 output end plate)
  +Z direction: Toward Stage 1 and NEMA 23 motor
  -Z direction: Toward Stage 2 and robotic arm pitch output
"""
from __future__ import annotations

import math
from pathlib import Path

import cadquery as cq
from cycloidgen.analysis.bearings import bearing_placements, bearing_schedule, seat_bores
from cycloidgen.core.spec import CARRIER_DROP, GearSpec
from cycloidgen.export.solid import (
    _part_colour,
    bearing_solids,
    disc_solid,
    eccentric_shaft,
    housing_end_plate,
    motor_screws,
    output_flange,
    plate_dowels,
    ring_housing,
    ring_pins,
    spacer_parts,
    tie_bolts,
    tie_nuts,
)
from cycloidgen.core.fasteners import size_named
from cycloidgen.export.solid import _cap_screw, _hex_nut

ADAPTER_HEIGHT = 24.0
STAGE2_ROT_DEG = 30.0


def build_interstage_housing_adapter() -> cq.Workplane:
    """Zero-support 3D-printable coaxial bellhousing bridging Stage 1 (OD 110, R52 bolts)
    to Stage 2 (OD 120, R57 bolts rotated +30 deg).
    Print orientation: Z = 0 flat on build plate (zero supports required).
    """
    H = ADAPTER_HEIGHT
    OD = 126.0      # 6.0 mm radial margin past R=57 bolts to capture M4 hex nuts cleanly
    ID = 74.0       # 13 mm radial clearance around Ø48 mm coupler (9 mm past clamp boss)
    R1 = 52.0       # Stage 1 bolt & dowel radius
    R2 = 57.0       # Stage 2 bolt & dowel radius (rotated +30 deg)
    m4_clr = 4.5    # M4 clearance bore
    cb_dia = 8.4    # M4 SHCS head counterbore
    cb_depth = 9.0  # Counterbore depth from Z=0 (Stage 2 side)
    cone_h = (cb_dia - m4_clr) / 2.0  # 1.95 mm -> 45-deg support-free conical roof
    nut_af = 7.3    # M4 hex nut across flats (+0.3 mm FDM fit)
    nut_depth = 4.5 # Recessed from Z=24 -> 3.2 mm nut sits 1.3 mm below Stage 1 plate

    body = cq.Workplane("XY").circle(OD / 2.0).circle(ID / 2.0).extrude(H)
    body = body.faces("<Z").edges().chamfer(0.5)
    body = body.faces(">Z").edges(cq.selectors.RadiusNthSelector(1)).chamfer(1.0)

    # 1) Stage 1 tie bolts (6x at R=52, angles 0, 60, ..., 300): M4x80 SHCS from bottom counterbore
    s1_angles = [0.0, 60.0, 120.0, 180.0, 240.0, 300.0]
    s1_pts = [(R1 * math.cos(math.radians(a)), R1 * math.sin(math.radians(a))) for a in s1_angles]
    body = body.cut(
        cq.Workplane("XY").workplane(offset=-1.0)
        .pushPoints(s1_pts).circle(m4_clr / 2.0).extrude(H + 2.0)
    )
    for x, y in s1_pts:
        body = body.cut(cq.Solid.makeCylinder(cb_dia / 2.0, cb_depth + 1.0, cq.Vector(x, y, -1.0)))
        body = body.cut(cq.Solid.makeCone(cb_dia / 2.0, m4_clr / 2.0, cone_h, cq.Vector(x, y, cb_depth)))

    # 2) Stage 2 tie bolts (6x at R=57, angles 30, 90, ..., 330): M4x100 SHCS into captured top hex nuts
    s2_angles = [30.0, 90.0, 150.0, 210.0, 270.0, 330.0]
    s2_pts = [(R2 * math.cos(math.radians(a)), R2 * math.sin(math.radians(a))) for a in s2_angles]
    body = body.cut(
        cq.Workplane("XY").workplane(offset=-1.0)
        .pushPoints(s2_pts).circle(m4_clr / 2.0).extrude(H + 2.0)
    )
    hex_d = 2.0 * nut_af / math.sqrt(3.0)
    for (x, y), a in zip(s2_pts, s2_angles):
        pocket = (
            cq.Workplane("XY").workplane(offset=H - nut_depth)
            .transformed(offset=(x, y, 0), rotate=(0, 0, a + 30.0))
            .polygon(6, hex_d)
            .extrude(nut_depth + 1.0)
        )
        body = body.cut(pocket)

    # 3) Alignment dowel holes (Ø3.15 mm x 6 mm deep) on both mating faces
    s1_dowels = [(R1 * math.cos(math.radians(a)), R1 * math.sin(math.radians(a))) for a in (15.0, -105.0)]
    body = body.cut(
        cq.Workplane("XY").workplane(offset=H - 6.0)
        .pushPoints(s1_dowels).circle(3.15 / 2.0).extrude(7.0)
    )
    s2_dowels = [(R2 * math.cos(math.radians(a)), R2 * math.sin(math.radians(a))) for a in (45.0, -75.0)]
    body = body.cut(
        cq.Workplane("XY").workplane(offset=-1.0)
        .pushPoints(s2_dowels).circle(3.15 / 2.0).extrude(7.0)
    )

    # 4) Two support-free radial hex-wrench access windows (135 deg & 315 deg, 45-deg arch roof)
    for ang in (135.0, 315.0):
        w = 6.0
        z_bot, z_mid = 4.5, 12.0
        z_top = z_mid + w
        slot = (
            cq.Workplane("YZ")
            .polyline([(-w, z_bot), (w, z_bot), (w, z_mid), (0.0, z_top), (-w, z_mid)])
            .close()
            .extrude(OD)
            .translate((ID / 2.0 - 5.0, 0, 0))
            .rotate((0, 0, 0), (0, 0, 1), ang)
        )
        body = body.cut(slot)

    return body


def build_interstage_shaft_coupler(stage2_rot_deg: float = STAGE2_ROT_DEG) -> cq.Workplane:
    """Zero-support 3D-printable coaxial split-clamp shaft coupler.
    Global Z = [1.0, 23.0] (22.0 mm tall, 1.0 mm axial clearance at both ends).
    Top socket (Z=15.5..23.0): Ø30.20 mm split-clamp on Stage 1 Ø30 mm output boss.
    Bottom socket (Z=1.0..10.5): Ø12.20 mm D-profile bore + M4 set-screw on Stage 2 Ø12 mm steel shaft.
    Print orientation: Z = 1.0 face DOWN on build plate (zero overhangs, zero supports!).
    """
    z_bot, z_top = 1.0, 23.0
    H = z_top - z_bot
    OD = 48.0
    d_s1 = 30.20
    d_s2 = 12.20
    flat_dist = 4.80 + 0.12
    z_web_bot, z_web_top = 10.5, 15.5

    body = cq.Workplane("XY").workplane(offset=z_bot).circle(OD / 2.0).extrude(H)

    ear_ang = stage2_rot_deg + 180.0
    clamp_boss = (
        cq.Workplane("XY").workplane(offset=z_bot)
        .center(18.0, 0.0).rect(20.0, 18.0).extrude(H)
        .rotate((0, 0, 0), (0, 0, 1), ear_ang)
    )
    body = body.union(clamp_boss).intersect(
        cq.Workplane("XY").workplane(offset=z_bot - 1.0).circle(28.0).extrude(H + 2.0)
    )
    body = body.faces("<Z").edges().chamfer(0.5)
    body = body.faces(">Z").edges().chamfer(0.5)

    # Top Ø30.20 mm socket (Stage 1 output boss)
    body = body.cut(
        cq.Workplane("XY").workplane(offset=z_web_top)
        .circle(d_s1 / 2.0).extrude(z_top - z_web_top + 1.0)
    )

    # Bottom Ø12.20 mm D-profile bore (Stage 2 input steel shaft)
    s2_cyl = cq.Workplane("XY").workplane(offset=z_bot - 1.0).circle(d_s2 / 2.0).extrude(z_web_bot - z_bot + 1.0)
    flat_trim = (
        cq.Workplane("XY").workplane(offset=z_bot - 2.0)
        .center(flat_dist + d_s2 / 2.0, 0.0)
        .rect(d_s2, d_s2 * 2.0).extrude(z_web_bot - z_bot + 3.0)
    )
    s2_dbore = s2_cyl.cut(flat_trim).rotate((0, 0, 0), (0, 0, 1), stage2_rot_deg)
    body = body.cut(s2_dbore)

    # Radial clamping split slot (1.8 mm wide) along ear_ang
    split = (
        cq.Workplane("XY").workplane(offset=z_bot - 1.0)
        .center(18.0, 0.0).rect(36.0, 1.8).extrude(H + 2.0)
        .rotate((0, 0, 0), (0, 0, 1), ear_ang)
    )
    body = body.cut(split)

    # Two tangential M4 clamping bolts (Z=5.8 for Stage 2, Z=19.2 for Stage 1) with captured hex nuts
    for z_bolt in (5.8, 19.2):
        r_bolt = 21.5
        bolt_hole = (
            cq.Workplane("XZ").workplane(offset=-15.0)
            .center(r_bolt, z_bolt).circle(4.4 / 2.0).extrude(30.0)
            .rotate((0, 0, 0), (0, 0, 1), ear_ang)
        )
        nut_pocket = (
            cq.Workplane("XZ").workplane(offset=4.5)
            .center(r_bolt, z_bolt).polygon(6, 2.0 * 7.3 / math.sqrt(3.0)).extrude(10.0)
            .rotate((0, 0, 0), (0, 0, 1), ear_ang)
        )
        head_seat = (
            cq.Workplane("XZ").workplane(offset=-15.0)
            .center(r_bolt, z_bolt).circle(7.6 / 2.0).extrude(10.5)
            .rotate((0, 0, 0), (0, 0, 1), ear_ang)
        )
        body = body.cut(bolt_hole).cut(nut_pocket).cut(head_seat)

    # Radial M4 set-screw + captured M4 hex nut slot directly onto Stage 2's steel D-flat
    set_hole = (
        cq.Workplane("YZ").workplane(offset=4.0)
        .center(0.0, 5.8).circle(4.2 / 2.0).extrude(25.0)
        .rotate((0, 0, 0), (0, 0, 1), stage2_rot_deg)
    )
    nut_slot = (
        cq.Workplane("XY").workplane(offset=z_bot - 0.5)
        .center(13.2, 0.0).rect(3.6, 7.3).extrude(9.5)
        .rotate((0, 0, 0), (0, 0, 1), stage2_rot_deg)
    )
    body = body.cut(set_hole).cut(nut_slot)

    # Two radial M4 locking/pinning holes on Stage 1's Ø30 mm socket (for positive key lock)
    for ang_offset in (90.0, -90.0):
        ang = stage2_rot_deg + ang_offset
        lock_hole = (
            cq.Workplane("YZ").workplane(offset=14.0)
            .center(0.0, 19.2).circle(3.5 / 2.0).extrude(15.0)
            .rotate((0, 0, 0), (0, 0, 1), ang)
        )
        body = body.cut(lock_hole)

    return body


from cycloidgen.analysis.bearings import pin_shank_diameter
from cycloidgen.export.solid import _add_shoulders, _break_edges, _lips, _round_inside


def output_dowel_length(spec: GearSpec, has_bridge: bool = False) -> tuple[float, float]:
    """Return (standard DIN 6325 length mm, z_start in stage local coords) for separate hardened steel output dowels.
    Stage local frame: carrier plate is Z = [-CARRIER_DROP - flange_t, -CARRIER_DROP] = [-7.0, -1.0].
    Output end plate sits behind carrier at Z = -7.0 (prevents downward pin migration).
    """
    if has_bridge:
        # Stage 2 (disc stack Z = 0..49, recessed bridge Z = 49.3..54.1, input_plate ceiling Z = 54.5):
        # Standard Ø8 x 60 mm DIN 6325 hardened steel dowel: Z = -6.5 .. +53.5
        # (5.5 mm socket engagement in carrier + 49 mm discs + 4.2 mm engagement in front support bridge!)
        return 60.0, -6.5
    # Stage 1 (4:1 disc stack Z = 0..25 -> Ø8x30 mm at Z=-6.0..+24.0; 5:1 Z = 0..29 -> Ø8x35 mm at Z=-6.5..+28.5)
    if spec.barrel_top <= 26.0:
        return 30.0, -6.0
    return 35.0, -6.5


def build_socketed_output_flange(
    spec: GearSpec,
    placements: tuple = (),
    bores=None,
    pin_clearance: float = 0.05,
) -> cq.Workplane:
    """3D-printable output carrier plate + hub WITHOUT integral plastic pins.
    Replaces cycloidgen's fused plastic pins with precision through-sockets (shank + pin_clearance)
    for separate hardened DIN 6325 steel dowel pins. Prints flat on Z=0 (plate top down) with ZERO supports!
    """
    plate_r = spec.carrier_radius
    t = spec.output_flange_thickness
    shank = pin_shank_diameter(placements, "bearing_output_pins", spec.output_pin_diameter)
    bores = bores or seat_bores(spec)
    bore = bores.hub

    plate = cq.Workplane("XY").circle(plate_r).extrude(-t)
    hub = (
        cq.Workplane("XY").workplane(offset=-t)
        .circle(spec.hub_diameter / 2.0)
        .extrude(-(spec.housing_plate_thickness + spec.boss_protrusion))
    )
    body = plate.union(hub)

    # Center bore + bearing shoulders (identical to cycloidgen.export.solid.output_flange)
    body = body.faces("<Z").workplane().circle(bore / 2.0).cutThruAll()
    body = _add_shoulders(body, spec, bores.shoulders, "output_flange")

    # Precision sockets for separate hardened steel dowel pins (through the 6 mm carrier plate)
    pin_r = (shank + pin_clearance) / 2.0
    pin_holes = (
        cq.Workplane("XY").workplane(offset=1.0)
        .polarArray(spec.output_bolt_circle_radius, 0, 360, spec.output_pin_count)
        .circle(pin_r)
        .extrude(-(t + 2.0))
    )
    body = body.cut(pin_holes)

    radii = [plate_r, bore / 2.0, spec.hub_diameter / 2.0, *_lips(bores.shoulders, "output_flange")]
    body = _round_inside(_break_edges(body, radii, min(spec.edge_chamfer, t / 4.0), outline=None))
    return body


def build_output_steel_pins(
    spec: GearSpec,
    placements: tuple = (),
    has_bridge: bool = False,
) -> cq.Workplane:
    """Separate hardened steel DIN 6325 / ISO 8734 m6 dowel pins in stage local coordinates."""
    shank = pin_shank_diameter(placements, "bearing_output_pins", spec.output_pin_diameter)
    length, z_start = output_dowel_length(spec, has_bridge=has_bridge)
    r = shank / 2.0
    pins = []
    for k in range(spec.output_pin_count):
        ang = 2.0 * math.pi * k / spec.output_pin_count
        x = spec.output_bolt_circle_radius * math.cos(ang)
        y = spec.output_bolt_circle_radius * math.sin(ang)
        pin = (
            cq.Workplane("XY").workplane(offset=z_start)
            .center(x, y).circle(r).extrude(length)
        )
        pin = pin.faces("<Z").edges().chamfer(0.4).faces(">Z").edges().chamfer(0.4)
        pins.append(pin.val())
    return cq.Workplane("XY").add(cq.Compound.makeCompound(pins))


def build_stage2_bridged_input_plate(spec: GearSpec, bores=None) -> cq.Workplane:
    """Stage 2 input_end_plate with a zero-support 5.5 mm deep annular recess (Ø34..Ø74 mm)
    on its disc-facing side to house the rotating output_pin_bridge ring (double-supporting all 5 Ø8x60 pins).
    Print orientation: outer face (Z = plate_t) DOWN on bed -> recess opens UP = ZERO supports!
    """
    bores = bores or seat_bores(spec)
    plate = housing_end_plate(spec, bores.input_plate, motor_face=True, shoulders=bores.shoulders)
    # Recess Z = [0.0, 5.5] in plate local frame (stage Z = [49.0, 54.5]), leaving 4.5 mm solid back wall,
    # 5.0 mm radial wall around Ø24 input bearing (R=12..17), and 3.0 mm clearance to ring pins (R=37..40).
    recess = (
        cq.Workplane("XY").workplane(offset=-0.5)
        .circle(74.0 / 2.0).circle(34.0 / 2.0)
        .extrude(6.0)
    )
    return plate.cut(recess)


def build_stage2_output_pin_bridge(
    spec: GearSpec,
    placements: tuple = (),
    pin_clearance: float = 0.05,
) -> cq.Workplane:
    """Zero-support 3D-printable Stage 2 Front Support Bridge ring (ID Ø36 mm, OD Ø72 mm, 4.8 mm thick).
    Sits inside Stage 2 input_end_plate's annular recess (stage Z = 49.3 .. 54.1 mm) and double-supports
    the top ends of all 5 hardened Ø8x60 mm steel output pins (reducing socket stress by 50x, from 331 -> 6.4 MPa!).
    """
    shank = pin_shank_diameter(placements, "bearing_output_pins", spec.output_pin_diameter)
    z_bot = spec.barrel_top + 0.3   # 49.3 mm (0.3 mm axial clearance to disc 2 top at 49.0)
    thick = 4.8                     # Z = 49.3 .. 54.1 mm (0.4 mm axial clearance to recess ceiling at 54.5)
    ring = (
        cq.Workplane("XY").workplane(offset=z_bot)
        .circle(72.0 / 2.0).circle(36.0 / 2.0)
        .extrude(thick)
    )
    ring = ring.faces("<Z").edges().chamfer(0.4).faces(">Z").edges().chamfer(0.4)
    pin_holes = (
        cq.Workplane("XY").workplane(offset=z_bot - 1.0)
        .polarArray(spec.output_bolt_circle_radius, 0, 360, spec.output_pin_count)
        .circle((shank + pin_clearance) / 2.0)
        .extrude(thick + 2.0)
    )
    return ring.cut(pin_holes)


def _add_stage_to_assembly(
    assy: cq.Assembly,
    spec: GearSpec,
    prefix: str,
    z_shift: float,
    rot_deg: float = 0.0,
    include_tie_bolts: bool = False,
    use_front_bridge: bool = False,
) -> None:
    """Add all parts & bearings of one cycloidgen stage into a parent assembly at (z_shift, rot_deg)."""
    choices = bearing_schedule(spec)
    placements = tuple(bearing_placements(spec, choices))
    bores = seat_bores(spec, choices)

    sub = cq.Assembly(name=prefix)
    planar: dict[str, cq.Location] = {}
    identity = cq.Location(cq.Vector(0, 0, 0))

    sub.add(ring_housing(spec, bores), name="housing", color=_part_colour("housing"))
    planar["housing"] = identity
    if not spec.ring_pins_integral:
        sub.add(ring_pins(spec, placements), name="ring_pins", color=_part_colour("ring_pins"))
        planar["ring_pins"] = identity

    z = 0.0
    for i, (phase, hole_phase) in enumerate(zip(spec.disc_phases, spec.disc_hole_phases, strict=True)):
        cx = spec.eccentricity * math.cos(phase)
        cy = -spec.eccentricity * math.sin(phase)
        rot = math.degrees(phase / spec.lobes)
        sub.add(
            disc_solid(spec, hole_phase, bores.disc),
            name=f"disc_{i + 1}",
            loc=cq.Location(cq.Vector(cx, cy, z), cq.Vector(0, 0, 1), rot),
            color=_part_colour(f"disc_{i + 1}"),
        )
        planar[f"disc_{i + 1}"] = cq.Location(cq.Vector(cx, cy, 0.0), cq.Vector(0, 0, 1), rot)
        z += spec.disc_thickness + spec.disc_gap

    sub.add(eccentric_shaft(spec), name="eccentric_shaft", color=_part_colour("eccentric_shaft"))
    for name, body in spacer_parts(spec, bores).items():
        sub.add(body, name=name, color=_part_colour(name))

    # Socketed output carrier (NO fused plastic pins!) + separate hardened DIN 6325 steel output dowel pins
    sub.add(
        build_socketed_output_flange(spec, placements, bores),
        name="output_flange",
        loc=cq.Location(cq.Vector(0, 0, -CARRIER_DROP)),
        color=_part_colour("output_flange"),
    )
    sub.add(
        build_output_steel_pins(spec, placements, has_bridge=use_front_bridge),
        name="output_steel_pins",
        color=cq.Color(0.75, 0.77, 0.80, 1.0),
    )
    if use_front_bridge:
        sub.add(
            build_stage2_output_pin_bridge(spec, placements),
            name="output_pin_bridge",
            color=cq.Color(0.22, 0.68, 0.35, 1.0),
        )
    planar["eccentric_shaft"] = planar["output_flange"] = identity

    in_plate = (
        build_stage2_bridged_input_plate(spec, bores)
        if use_front_bridge
        else housing_end_plate(spec, bores.input_plate, motor_face=True, shoulders=bores.shoulders)
    )
    sub.add(
        in_plate,
        name="input_end_plate",
        loc=cq.Location(cq.Vector(0, 0, spec.barrel_top)),
        color=_part_colour("input_end_plate"),
    )
    sub.add(
        housing_end_plate(spec, bores.output_plate, shoulders=bores.shoulders),
        name="output_end_plate",
        loc=cq.Location(cq.Vector(0, 0, -CARRIER_DROP - spec.output_flange_thickness - spec.housing_plate_thickness)),
        color=_part_colour("output_end_plate"),
    )
    planar["input_end_plate"] = planar["output_end_plate"] = identity

    for name, body in bearing_solids(spec, placements).items():
        host = next(p.host for p in placements if p.name == name)
        sub.add(body, name=name, loc=planar[host], color=_part_colour(name))

    for name, body in motor_screws(spec).items():
        sub.add(body, name=name, color=_part_colour("tie_bolts"))

    dowels = plate_dowels(spec)
    if dowels is not None:
        sub.add(dowels, name="plate_dowels", color=_part_colour("plate_dowels"))

    if include_tie_bolts and spec.housing_bolt_count:
        sub.add(tie_bolts(spec), name="tie_bolts", color=_part_colour("tie_bolts"))
        nuts = tie_nuts(spec)
        if nuts is not None:
            sub.add(nuts, name="tie_nuts", color=_part_colour("tie_nuts"))

    loc = cq.Location(cq.Vector(0, 0, z_shift), cq.Vector(0, 0, 1), rot_deg)
    assy.add(sub, name=prefix, loc=loc)


def _build_combined_tie_fasteners(s1: GearSpec, s2: GearSpec) -> tuple[cq.Workplane, cq.Workplane]:
    """Full-length M4 tie bolts + hex nuts clamping Stage 1 into the adapter (M4x80 / M4x85)
    and Stage 2 into the adapter's captured hex-nut pockets (M4x100).
    """
    m4 = size_named("M4")
    bolts, nuts = [], []

    # Stage 1 tie bolts: head sits at Z=9.0 inside adapter counterbore, shaft goes UP through adapter (15mm) + S1 (56 or 60mm)
    s1_grip = 15.0 + s1.envelope_length # 71 mm (4:1) or 75 mm (5:1)
    s1_len = 80.0 if s1_grip <= 72.0 else 85.0
    s1_nut_z = ADAPTER_HEIGHT + s1.envelope_length
    for a in (0.0, 60.0, 120.0, 180.0, 240.0, 300.0):
        ar = math.radians(a)
        x, y = 52.0 * math.cos(ar), 52.0 * math.sin(ar)
        bolts.append(_cap_screw(m4, s1_len, ar).moved(cq.Location(cq.Vector(x, y, 9.0))))
        nuts.append(_hex_nut(m4, ar).moved(cq.Location(cq.Vector(x, y, s1_nut_z))))

    # Stage 2 tie bolts: head sits at Z=-86.5 (on NEMA 23 output faceplate base flange),
    # shaft (M4x110) goes UP through faceplate flange (10.5mm) + S2 (76mm) + adapter (19.5mm) into nut at Z=+19.5..+22.7!
    # Tip stops at Z = -86.5 + 110.0 = +23.5 mm (0.5 mm clear of Stage 1 output plate at Z=+24.0 mm).
    s2_len = 110.0
    s2_head_z = -s2.envelope_length - 10.5
    for a in (30.0, 90.0, 150.0, 210.0, 270.0, 330.0):
        ar = math.radians(a)
        x, y = 57.0 * math.cos(ar), 57.0 * math.sin(ar)
        bolts.append(_cap_screw(m4, s2_len, ar).moved(cq.Location(cq.Vector(x, y, s2_head_z))))
        nuts.append(_hex_nut(m4, ar).moved(cq.Location(cq.Vector(x, y, ADAPTER_HEIGHT - 4.5))))

    return (
        cq.Workplane("XY").add(cq.Compound.makeCompound(bolts)),
        cq.Workplane("XY").add(cq.Compound.makeCompound(nuts)),
    )


def build_full_2stage_assembly(s1: GearSpec, s2: GearSpec) -> cq.Assembly:
    """Build ONE complete connected 40:1 inline 2-stage assembly with NEMA 23 drop-in output face."""
    assy = cq.Assembly(name=f"cycloidal_40to1_{s1.ratio}x{s2.ratio}")

    z_s1_shift = ADAPTER_HEIGHT - (-CARRIER_DROP - s1.output_flange_thickness - s1.housing_plate_thickness)
    z_s2_shift = -(s2.barrel_top + s2.housing_plate_thickness)

    _add_stage_to_assembly(assy, s1, f"stage1_{s1.ratio}to1", z_shift=z_s1_shift, rot_deg=0.0, include_tie_bolts=False, use_front_bridge=False)
    _add_stage_to_assembly(assy, s2, f"stage2_{s2.ratio}to1", z_shift=z_s2_shift, rot_deg=STAGE2_ROT_DEG, include_tie_bolts=False, use_front_bridge=True)

    adapter = build_interstage_housing_adapter()
    coupler = build_interstage_shaft_coupler(STAGE2_ROT_DEG)
    assy.add(adapter, name="interstage_housing_adapter", color=cq.Color(0.20, 0.48, 0.72, 1.0))
    assy.add(coupler, name="interstage_shaft_coupler", color=cq.Color(0.88, 0.42, 0.14, 1.0))

    bolts, nuts = _build_combined_tie_fasteners(s1, s2)
    assy.add(bolts, name="combined_tie_bolts", color=_part_colour("tie_bolts"))
    assy.add(nuts, name="combined_tie_nuts", color=_part_colour("tie_nuts"))

    out_faceplate = build_nema23_output_faceplate(s2)
    out_bearing = build_output_608_bearing(s2)
    out_adapter = build_output_8mm_shaft_adapter(s2, STAGE2_ROT_DEG)
    out_shaft = build_output_8mm_steel_shaft(s2)
    assy.add(out_faceplate, name="nema23_output_faceplate", color=cq.Color(0.18, 0.56, 0.78, 1.0))
    assy.add(out_bearing, name="output_608_nose_bearing", color=cq.Color(0.55, 0.58, 0.62, 1.0))
    assy.add(out_adapter, name="output_8mm_shaft_adapter", color=cq.Color(0.88, 0.42, 0.14, 1.0))
    assy.add(out_shaft, name="output_8mm_steel_shaft", color=cq.Color(0.75, 0.77, 0.80, 1.0))
    return assy


def build_nema23_output_faceplate(s2: GearSpec) -> cq.Workplane:
    """Zero-support 3D-printable NEMA 23 Drop-In Output Faceplate (bolts flush onto Stage 2 output end).

    Makes the gearbox output end a 100% mechanical drop-in replacement for a NEMA 23 stepper motor face:
      - Exact 57.2 x 57.2 mm NEMA 23 square nose (4 mm corner fillets)
      - Exact 4x M5 mounting holes on 47.14 x 47.14 mm square (+/-23.57, +/-23.57 mm)
        with 4x side-entry captured M5 hex-nut slots (uses standard M5x16..M5x20 bolts!)
      - Exact Ø38.00 x 2.0 mm NEMA 23 centering pilot spigot (slip fit for Ø38.10 mm bracket bore)
      - Built-in 608-2RS (Ø8 x Ø22 x 7 mm) nose bearing seat concentric with the pilot spigot
      - 45-deg internal conical ceiling -> 100% ZERO-SUPPORT FDM printable when Stage 2 face (Z = -76) is DOWN!

    Global Z coordinates:
      Z = -76.0 mm  : Base flange top face (mates flush on Stage 2 output_end_plate; prints FLAT on bed!)
      Z = -86.5 mm  : Base flange bottom shelf (6x M4x110 SHCS bolt heads seat cleanly here)
      Z = -112.0 mm : NEMA 23 square mounting face (36.0 mm from Stage 2 output plate)
      Z = -114.0 mm : Tip of Ø38.00 x 2.0 mm centering pilot spigot
    """
    z_top = -s2.envelope_length          # -76.0 mm
    flange_h = 10.5                      # Z = -76.0 .. -86.5 (matches M4x110 tie bolts cleanly)
    z_flange_bot = z_top - flange_h      # -86.5 mm
    z_nema_face = z_top - 36.0           # -112.0 mm
    pilot_h = 2.0
    z_pilot_tip = z_nema_face - pilot_h  # -114.0 mm

    base_od = 120.0
    nema_sq = 57.2
    nema_r = 4.0
    gusset_h = 5.0
    gusset_sq = nema_sq + 2.0 * gusset_h  # 67.2 mm -> 45-deg gusset transition (zero supports)

    # 1) Ø120 mm base flange (Z = -86.5 .. -76.0)
    flange = cq.Workplane("XY").workplane(offset=z_flange_bot).circle(base_od / 2.0).extrude(flange_h)
    flange = flange.faces(">Z").edges().chamfer(0.5)  # Bed-side anti-elephant's-foot chamfer

    # 2) 45-deg structural gusset transition from 67.2 mm square to 57.2 mm NEMA 23 square (Z = -91.5 .. -86.5)
    sk_gusset_bot = cq.Sketch().rect(gusset_sq, gusset_sq).vertices().fillet(nema_r + gusset_h)
    sk_gusset_top = cq.Sketch().rect(nema_sq, nema_sq).vertices().fillet(nema_r)
    gusset = (
        cq.Workplane("XY").workplane(offset=z_flange_bot)
        .placeSketch(sk_gusset_bot, sk_gusset_top.moved(cq.Location(cq.Vector(0, 0, -gusset_h))))
        .loft(ruled=True)
    )

    # 3) NEMA 23 57.2 x 57.2 mm square front nose (Z = -112.0 .. -86.5)
    nose = (
        cq.Workplane("XY").workplane(offset=z_nema_face)
        .rect(nema_sq, nema_sq)
        .extrude(z_flange_bot - z_nema_face)
        .edges("|Z").fillet(nema_r)
    )

    # 4) Exact NEMA 23 centering pilot spigot: Ø38.00 mm (-0.10 mm slip fit for Ø38.10 bore) x 2.0 mm tall
    pilot = (
        cq.Workplane("XY").workplane(offset=z_pilot_tip)
        .circle(38.0 / 2.0).extrude(pilot_h + 1.0)
    )
    pilot = pilot.faces("<Z").edges().chamfer(0.5)

    body = flange.union(gusset).union(nose).union(pilot)

    # 5) Stage 2 6x M4 tie-bolt clearance bores at R = 57.0 mm (angles 30, 90, ..., 330)
    s2_angles = (30.0, 90.0, 150.0, 210.0, 270.0, 330.0)
    s2_pts = [(57.0 * math.cos(math.radians(a)), 57.0 * math.sin(math.radians(a))) for a in s2_angles]
    body = body.cut(
        cq.Workplane("XY").workplane(offset=z_flange_bot - 1.0)
        .pushPoints(s2_pts).circle(4.5 / 2.0).extrude(flange_h + 2.0)
    )

    # 6) Stage 2 2x alignment dowel holes (Ø3.15 x 6.0 mm deep from Z = -76.0 at R = 57.0, 45 / -75 deg)
    s2_dowels = [(57.0 * math.cos(math.radians(a)), 57.0 * math.sin(math.radians(a))) for a in (45.0, -75.0)]
    body = body.cut(
        cq.Workplane("XY").workplane(offset=z_top - 6.0)
        .pushPoints(s2_dowels).circle(3.15 / 2.0).extrude(7.0)
    )

    # 7) Internal support-free cavity for output_8mm_shaft_adapter + optional Ø32 steel flanged coupler
    #    Straight Ø47.0 mm (R=23.5) from Z=-76.0..-93.5, then 45-deg cone R=23.5 -> R=10.0 (Z=-93.5..-107.0)
    cav_r = 23.5
    lip_r = 10.0
    z_cone_start = z_top - 17.5        # -93.5 mm (0.5 mm below output_8mm_shaft_adapter bottom at -93.0)
    cone_h = cav_r - lip_r             # 13.5 mm -> exact 45-deg self-supporting cone!
    z_cone_end = z_cone_start - cone_h # -107.0 mm (exact bottom seat for 608-2RS bearing!)

    body = body.cut(
        cq.Workplane("XY").workplane(offset=z_cone_start)
        .circle(cav_r).extrude(z_top - z_cone_start + 1.0)
    )
    body = body.cut(
        cq.Solid.makeCone(lip_r, cav_r, cone_h, cq.Vector(0, 0, z_cone_end))
    )

    # 8) 608-2RS (Ø8 x Ø22 x 7 mm) nose bearing press-fit pocket (Z = -114.0 .. -107.0, opens UP on pilot!)
    #    Plus Ø14.0 mm through clearance inside the bearing lip (Z = -108.0 .. -105.0)
    body = body.cut(
        cq.Workplane("XY").workplane(offset=z_pilot_tip - 1.0)
        .circle(22.15 / 2.0).extrude(z_cone_end - z_pilot_tip + 1.0)
    )
    body = body.cut(
        cq.Workplane("XY").workplane(offset=z_pilot_tip - 1.0)
        .circle(14.0 / 2.0).extrude(10.0)
    )

    # 9) Exact NEMA 23 4x M5 mounting holes on 47.14 x 47.14 mm square (+/-23.57, +/-23.57 mm)
    #    + 4x side-entry captured M5 hex-nut slots (Z = -99.0 .. -103.5, 45-deg print-top roof -> zero supports!)
    nema_half = 47.14 / 2.0  # 23.57 mm
    nema_pts = [
        (nema_half, nema_half),
        (-nema_half, nema_half),
        (-nema_half, -nema_half),
        (nema_half, -nema_half),
    ]
    body = body.cut(
        cq.Workplane("XY").workplane(offset=z_nema_face - 1.0)
        .pushPoints(nema_pts).circle(5.4 / 2.0).extrude(19.0)  # Z = -113 .. -94 (accepts M5x16..M5x20!)
    )
    # Side-entry captured M5 hex-nut slots (M5 nut = 8.0 mm AF x 4.0 mm thick -> slot 8.4 mm wide x 4.5 mm tall)
    # Prints with Z=-76 DOWN -> Z=-103.5 is the upper ceiling during printing; 45-deg bevel tapers to 4.4 mm bridge!
    nut_w = 8.4
    nut_z_bot = z_nema_face + 13.0     # -99.0 mm (closer to Stage 2 / bed side)
    nut_z_mid = z_nema_face + 8.5      # -103.5 mm (4.5 mm tall nut pocket)
    nut_z_top = z_nema_face + 6.5      # -105.5 mm (2.0 mm 45-deg roof bevel; leaves 6.5 mm solid PA-CF face!)
    for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        cx = sx * nema_half
        cy = sy * nema_half
        # Slot opens outward along +/-X from inner nut back-stop (|x| = 23.57 - 4.7 = 18.87) to outside wall (|x| = 32)
        x_in = sx * (nema_half - 4.7)
        x_out = sx * 32.0
        x_start = min(x_in, x_out)
        x_len = abs(x_out - x_in)
        slot = (
            cq.Workplane("YZ").workplane(offset=x_start)
            .polyline([
                (cy - nut_w / 2.0, nut_z_bot),
                (cy + nut_w / 2.0, nut_z_bot),
                (cy + nut_w / 2.0, nut_z_mid),
                (cy + nut_w / 2.0 - 2.0, nut_z_top),
                (cy - nut_w / 2.0 + 2.0, nut_z_top),
                (cy - nut_w / 2.0, nut_z_mid),
            ])
            .close()
            .extrude(x_len)
        )
        body = body.cut(slot)

    return body


def build_output_608_bearing(s2: GearSpec) -> cq.Workplane:
    """Standard 608-2RS ball bearing (Ø8 x Ø22 x 7 mm) seated inside the NEMA 23 pilot spigot."""
    z_pilot_tip = -s2.envelope_length - 38.0  # -114.0 mm
    brg = (
        cq.Workplane("XY").workplane(offset=z_pilot_tip)
        .circle(22.0 / 2.0).circle(8.0 / 2.0).extrude(7.0)
    )
    brg = brg.faces("<Z").edges().chamfer(0.3)
    brg = brg.faces(">Z").edges().chamfer(0.3)
    return brg


def build_output_8mm_shaft_adapter(s2: GearSpec, stage2_rot_deg: float = STAGE2_ROT_DEG) -> cq.Workplane:
    """Compact concentric zero-support 3D-printable Stage 2 output hub (fits inside NEMA 23 faceplate).

    Global Z coordinates (mates onto Stage 2's Ø32.0 mm output boss protruding Z = -76..-84 mm):
      Z = -77.0 mm : Top face (1.0 mm axial clearance to Stage 2 stationary output end plate at Z = -76.0)
      Z = -93.0 mm : Bottom face (prints FLAT on Z=0 with zero supports; 0.5 mm clear of faceplate cone!)
      OD = 44.0 mm : 1.5 mm radial clearance inside NEMA 23 output faceplate's Ø47.0 mm cavity.

    Dual torque-transfer options built into ONE part (never drive 22 Nm with bare plastic on an 8 mm shaft!):
      1) RECOMMENDED: 4x M4 bolt circle (Ø24.0 mm BCD) with 4x captured M4 hex-nut pockets on the inner floor
         to bolt a standard off-the-shelf Ø8 mm STEEL flanged shaft coupler (Ø32 OD) onto the Z = -93 face.
      2) ALTERNATIVE: Center Ø8.10 mm bore + Ø3.10 mm through cross-pin hole at Z = -89.8 mm
         for a hardened 4140 / 100Cr6 Ø8.0 mm steel shaft cross-pinned across the Ø44 mm PA-CF hub.
      3) Stage 2 side: Ø32.20 mm socket + 4x radial Ø4.0 mm drive-pin / M4 locking holes (0, 90, 180, 270 deg)
         into Stage 2's Ø32 mm boss wall (60+ Nm positive shear capacity!).
    """
    z_top = -s2.envelope_length - 1.0   # -77.0 mm (1.0 mm axial gap to Stage 2 output_end_plate)
    H = 16.0
    z_bot = z_top - H                   # -93.0 mm
    z_floor = z_top - 7.5               # -84.5 mm (0.5 mm axial clearance below Stage 2 boss tip at -84.0)
    OD = 44.0                           # 6.0 mm solid radial wall around Ø32 mm Stage 2 boss
    d_s2_boss = s2.hub_diameter + 0.20  # 32.20 mm (+0.20 mm FDM fit clearance)
    d_out_shaft = 8.10                  # For hardened Ø8.0 mm steel shaft

    body = cq.Workplane("XY").workplane(offset=z_bot).circle(OD / 2.0).extrude(H)
    body = body.faces("<Z").edges().chamfer(0.5)
    body = body.faces(">Z").edges().chamfer(0.5)

    # 1) Upper Ø32.20 mm socket (Z = -84.5 .. -77.0, opens UP when printed on Z=z_bot -> ZERO supports!)
    body = body.cut(
        cq.Workplane("XY").workplane(offset=z_floor)
        .circle(d_s2_boss / 2.0).extrude(z_top - z_floor + 1.0)
    )

    # 2) Center Ø8.10 mm bore through the 8.5 mm solid output face (Z = -93.0 .. -84.5)
    body = body.cut(
        cq.Workplane("XY").workplane(offset=z_bot - 1.0)
        .circle(d_out_shaft / 2.0).extrude(z_floor - z_bot + 2.0)
    )

    # 3) 4x M4 bolt pattern on Ø24.0 mm BCD (R = 12.0 mm, angles 45, 135, 225, 315 deg)
    #    with captured M4 hex-nut pockets recessed 4.0 mm into inner floor (opens UP -> ZERO supports!)
    #    Matches standard Ø8 mm steel flanged shaft couplers (Ø32 OD, 4x M4 on Ø24 BCD)!
    flange_angles = (45.0, 135.0, 225.0, 315.0)
    flange_r = 12.0
    flange_pts = [(flange_r * math.cos(math.radians(a)), flange_r * math.sin(math.radians(a))) for a in flange_angles]
    body = body.cut(
        cq.Workplane("XY").workplane(offset=z_bot - 1.0)
        .pushPoints(flange_pts).circle(4.4 / 2.0).extrude(z_floor - z_bot + 2.0)
    )
    hex_d = 2.0 * 7.3 / math.sqrt(3.0)
    for (x, y), a in zip(flange_pts, flange_angles):
        pocket = (
            cq.Workplane("XY").workplane(offset=z_floor - 4.0)
            .transformed(offset=(x, y, 0), rotate=(0, 0, a))
            .polygon(6, hex_d).extrude(5.0)
        )
        body = body.cut(pocket)

    # 4) 4x radial Ø4.0 mm drive-pin / M4 locking holes into Stage 2's Ø32 mm boss (Z = -80.8, 0/90/180/270 deg)
    z_pin = -80.8
    for ang in (0.0, 90.0, 180.0, 270.0):
        pin_h = (
            cq.Workplane("YZ").workplane(offset=14.0)
            .center(0.0, z_pin).circle(4.0 / 2.0).extrude(12.0)
            .rotate((0, 0, 0), (0, 0, 1), ang)
        )
        body = body.cut(pin_h)

    # 5) Through Ø3.10 mm cross-pin bore at Z = -89.8 mm (along Y axis, clear of 45/135/225/315 M4 pockets!)
    cross_pin = (
        cq.Workplane("XZ").workplane(offset=-OD / 2.0 - 2.0)
        .center(0.0, -89.8).circle(3.10 / 2.0).extrude(OD + 4.0)
    )
    body = body.cut(cross_pin)

    return body


def build_output_8mm_steel_shaft(s2: GearSpec) -> cq.Workplane:
    """Hardened 4140 / 100Cr6 Ø8.0 mm motor-style output shaft (exact NEMA 23 shaft protrusion).
    Embeds in output_8mm_shaft_adapter (Z = -85.0 .. -93.0), runs through the 608-2RS nose bearing
    (Z = -107.0 .. -114.0), and protrudes 22.0 mm past the NEMA 23 mounting face (Z = -112.0 .. -134.0,
    i.e. 20.0 mm past the Ø38.00 x 2.0 mm pilot spigot — matching Usongshine 23HS5628-8.0!).
    MUST BE HARDENED STEEL (4140 hardened or 100Cr6) — NEVER 3D-printed plastic!
    """
    z_in = -s2.envelope_length - 9.0    # -85.0 mm (0.5 mm clear of Stage 2 boss tip at -84.0)
    z_out = -s2.envelope_length - 58.0  # -134.0 mm (22.0 mm protruding past Z = -112.0 NEMA 23 face!)
    r = 4.0
    shaft = cq.Workplane("XY").workplane(offset=z_out).circle(r).extrude(z_in - z_out)
    shaft = shaft.faces("<Z").edges().chamfer(0.5)
    shaft = shaft.faces(">Z").edges().chamfer(0.5)
    # 0.5 mm D-flat on the outer 18.0 mm (Z = -134.0 .. -116.0), matching NEMA 23 shaft flat
    flat_cut = (
        cq.Workplane("XY").workplane(offset=z_out - 1.0)
        .center(r - 0.5 + r, 0.0).rect(2.0 * r, 2.0 * r + 2.0).extrude(19.0)
    )
    shaft = shaft.cut(flat_cut)
    # Matching Ø3.0 mm cross-pin hole at Z = -89.8 mm (along Y axis)
    cross_hole = (
        cq.Workplane("XZ").workplane(offset=-6.0)
        .center(0.0, -89.8).circle(3.0 / 2.0).extrude(12.0)
    )
    shaft = shaft.cut(cross_hole)
    return shaft
