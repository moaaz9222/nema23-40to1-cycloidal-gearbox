#!/usr/bin/env python3
"""Reproducible generator for the 2-stage inline 40:1 (4:1 x 10:1) NEMA 23 cycloidal gearbox.

Run from the cycloidgen repo root:
    .venv/bin/python nema23_40to1_output/generate_40to1_design.py
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import cycloidgen.core.spec as sp
import cycloidgen.viz.appearance as app
from cycloidgen.analysis import analyse
from cycloidgen.core.designfile import design_dict
from cycloidgen.core.motor import MOTOR_FRAMES, MotorFrame, MotorKind
from cycloidgen.core.spec import GearSpec, Material, Process
from cycloidgen.export import write_bundle


def register_custom_hardware() -> None:
    """Register the 8.0 mm shaft NEMA 23 frame and FDM CF-reinforced engineering polymers."""
    MOTOR_FRAMES["NEMA 23 (8mm)"] = MotorFrame(
        name="NEMA 23 (8mm)",
        bolt_span=47.14,
        bolt_diameter=5.5,
        pilot_diameter=38.1,
        pilot_depth=1.6,
        shaft_diameter=8.0,
        max_radial_N=75.0,
        body_width=56.4,
        body_length=56.0,
        shaft_length=21.0,
        shaft_flat=0.5,
        fixing="through",
        screw="M5",
        fixing_depth=5.0,
    )
    pa_cf = Material(
        name="PA-CF (PA6-CF)",
        E_GPa=4.5,
        nu=0.38,
        sigma_contact_MPa=45.0,
        density_g_cm3=1.15,
        sigma_yield_MPa=65.0,
        pv_limit_MPa_m_s=0.14,
        max_service_temp_C=110.0,
        sigma_ultimate_MPa=70.0,
    )
    sp.MATERIALS[pa_cf.name] = pa_cf
    sp.PRINT_MATERIALS = sp.PRINT_MATERIALS | frozenset({pa_cf.name})
    app.FINISHES[pa_cf.name] = app.Finish(None, 0.0, 0.65)


def build_specs() -> tuple[GearSpec, GearSpec]:
    stage1 = GearSpec(
        lobes=4,
        pin_circle_radius=42.0,
        pin_radius=7.0,
        eccentricity=2.8,
        disc_thickness=12.0,
        disc_count=2,
        disc_gap=1.0,
        input_shaft_diameter=12.0,
        eccentric_cam_diameter=18.0,
        center_bore_diameter=24.0,
        output_bolt_circle_radius=22.0,
        output_pin_count=6,
        output_pin_diameter=8.0,
        housing_wall=6.0,
        end_plate_thickness=12.0,
        output_hub_diameter=30.0,
        process=Process.FDM,
        profile_clearance=0.12,
        hole_clearance=0.15,
        disc_material="PA-CF (PA6-CF)",
        pin_material="Bearing steel 100Cr6",
        housing_material="PA-CF (PA6-CF)",
        shaft_material="Steel 1045",
        lubricant="Grease NLGI 2 (EP, moly)",
        ring_pins_are_rollers=True,
        output_pins_are_rollers=False,
        ring_pin_roller="HK1010",
        cam_bearing="HK1812",
        shaft_bearing="6801",
        output_bearing="6806",
        output_bearing_fitted=True,
        motor_frame="NEMA 23 (8mm)",
        motor_kind=MotorKind.STEPPER,
        motor_supply_V=24.0,
        motor_resistance_ohm=0.9,
        motor_rated_current_A=2.2,
        motor_holding_torque_Nm=0.99,
        motor_inductance_mH=2.5,
        motor_steps_per_rev=200,
        input_rpm=160.0,
        output_torque_Nm=1.55,
    )

    stage2 = GearSpec(
        lobes=10,
        pin_circle_radius=47.0,
        pin_radius=7.0,
        eccentricity=2.8,
        disc_thickness=24.0,
        disc_count=2,
        disc_gap=1.0,
        input_shaft_diameter=12.0,
        eccentric_cam_diameter=20.0,
        center_bore_diameter=26.0,
        output_bolt_circle_radius=25.5,
        output_pin_count=5,
        output_pin_diameter=12.0,
        housing_wall=6.0,
        end_plate_thickness=10.0,
        process=Process.FDM,
        profile_clearance=0.12,
        hole_clearance=0.15,
        disc_material="PA-CF (PA6-CF)",
        pin_material="Bearing steel 100Cr6",
        housing_material="PA-CF (PA6-CF)",
        shaft_material="Steel 1045",
        lubricant="Grease NLGI 2 (EP, moly)",
        ring_pins_are_rollers=True,
        output_pins_are_rollers=True,
        ring_pin_roller="HK1010",
        output_pin_roller="HK0808",
        cam_bearing="HK2020",
        shaft_bearing="6901",
        output_bearing_fitted=False,
        input_rpm=40.0,
        output_torque_Nm=14.5,
    )
    return stage1, stage2


def main() -> None:
    register_custom_hardware()
    stage1, stage2 = build_specs()
    out_root = Path(__file__).resolve().parent
    for tag, spec in [("stage1_4to1", stage1), ("stage2_10to1", stage2)]:
        analysis = analyse(spec)
        assert analysis.report.ok, f"{tag} failed checks: {analysis.report.errors}"
        target = out_root / tag
        write_bundle(spec, target)
        (target / "design_pa_cf.json").write_text(
            json.dumps(design_dict(spec), indent=2), encoding="utf-8"
        )
        stock_spec = spec.model_copy(
            update={
                "disc_material": "POM (Delrin)",
                "housing_material": "POM (Delrin)",
                "motor_frame": "NEMA 23" if spec.motor_frame == "NEMA 23 (8mm)" else spec.motor_frame,
            }
        )
        (target / "design_stock_gui.json").write_text(
            json.dumps(design_dict(stock_spec), indent=2), encoding="utf-8"
        )
        print(f"Exported {tag} to {target}")


if __name__ == "__main__":
    main()
