#!/usr/bin/env python3
"""Reproducible generator for all 6 ranked 40:1 NEMA 23 cycloidal gearbox variants.

Run from the cycloidgen repo root (or with cycloidgen installed in your Python environment):
    python generate_40to1_design.py
"""
from __future__ import annotations

import json
import shutil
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
    cf_mats = {
        "PA-CF (PA6-CF)": Material(
            name="PA-CF (PA6-CF)", E_GPa=4.5, nu=0.38, sigma_contact_MPa=45.0,
            density_g_cm3=1.15, sigma_yield_MPa=65.0, pv_limit_MPa_m_s=0.14,
            max_service_temp_C=110.0, sigma_ultimate_MPa=70.0,
        ),
        "PET-CF (annealed)": Material(
            name="PET-CF (annealed)", E_GPa=5.8, nu=0.36, sigma_contact_MPa=48.0,
            density_g_cm3=1.29, sigma_yield_MPa=70.0, pv_limit_MPa_m_s=0.10,
            max_service_temp_C=130.0, sigma_ultimate_MPa=75.0,
        ),
        "ABS-CF": Material(
            name="ABS-CF", E_GPa=4.0, nu=0.35, sigma_contact_MPa=35.0,
            density_g_cm3=1.09, sigma_yield_MPa=50.0, pv_limit_MPa_m_s=0.07,
            max_service_temp_C=85.0, sigma_ultimate_MPa=55.0,
        ),
    }
    sp.MATERIALS.update(cf_mats)
    sp.PRINT_MATERIALS = sp.PRINT_MATERIALS | frozenset(cf_mats.keys())
    for k in cf_mats:
        app.FINISHES[k] = app.Finish(None, 0.0, 0.65)


def make_s1_4to1(mat: str, current_A: float = 2.2) -> GearSpec:
    return GearSpec(
        lobes=4, pin_circle_radius=42.0, pin_radius=7.0, eccentricity=2.8,
        disc_thickness=12.0, disc_count=2, disc_gap=1.0,
        input_shaft_diameter=12.0, eccentric_cam_diameter=18.0, center_bore_diameter=24.0,
        output_bolt_circle_radius=22.0, output_pin_count=6, output_pin_diameter=8.0,
        housing_wall=6.0, end_plate_thickness=12.0, output_hub_diameter=30.0,
        process=Process.FDM, profile_clearance=0.12, hole_clearance=0.15,
        disc_material=mat, pin_material="Bearing steel 100Cr6",
        housing_material=mat, shaft_material="Steel 1045",
        lubricant="Grease NLGI 2 (EP, moly)",
        ring_pins_are_rollers=True, output_pins_are_rollers=False,
        ring_pin_roller="HK1010", cam_bearing="HK1812",
        shaft_bearing="6801", output_bearing="6806",
        output_bearing_fitted=True,
        motor_frame="NEMA 23 (8mm)", motor_kind=MotorKind.STEPPER,
        motor_supply_V=24.0, motor_resistance_ohm=0.9,
        motor_rated_current_A=current_A, motor_holding_torque_Nm=round(1.26 * current_A / 2.8, 3),
        motor_inductance_mH=2.5, motor_steps_per_rev=200,
        input_rpm=160.0, output_torque_Nm=1.55,
    )


def make_s2_10to1(mat: str) -> GearSpec:
    return GearSpec(
        lobes=10, pin_circle_radius=47.0, pin_radius=7.0, eccentricity=2.8,
        disc_thickness=24.0, disc_count=2, disc_gap=1.0,
        input_shaft_diameter=12.0, eccentric_cam_diameter=20.0, center_bore_diameter=26.0,
        output_bolt_circle_radius=25.5, output_pin_count=5, output_pin_diameter=12.0,
        housing_wall=6.0, end_plate_thickness=10.0,
        process=Process.FDM, profile_clearance=0.12, hole_clearance=0.15,
        disc_material=mat, pin_material="Bearing steel 100Cr6",
        housing_material=mat, shaft_material="Steel 1045",
        lubricant="Grease NLGI 2 (EP, moly)",
        ring_pins_are_rollers=True, output_pins_are_rollers=True,
        ring_pin_roller="HK1010", output_pin_roller="HK0808", cam_bearing="HK2020",
        shaft_bearing="6901", output_bearing_fitted=False,
        input_rpm=40.0, output_torque_Nm=14.5,
    )


def make_s1_5to1(mat: str, current_A: float = 2.2) -> GearSpec:
    return GearSpec(
        lobes=5, pin_circle_radius=42.0, pin_radius=7.0, eccentricity=3.0,
        disc_thickness=14.0, disc_count=2, disc_gap=1.0,
        input_shaft_diameter=12.0, eccentric_cam_diameter=18.0, center_bore_diameter=24.0,
        output_bolt_circle_radius=22.0, output_pin_count=6, output_pin_diameter=8.0,
        housing_wall=6.0, end_plate_thickness=12.0, output_hub_diameter=30.0,
        process=Process.FDM, profile_clearance=0.12, hole_clearance=0.15,
        disc_material=mat, pin_material="Bearing steel 100Cr6",
        housing_material=mat, shaft_material="Steel 1045",
        lubricant="Grease NLGI 2 (EP, moly)",
        ring_pins_are_rollers=True, output_pins_are_rollers=False,
        ring_pin_roller="HK1010", cam_bearing="HK1812",
        shaft_bearing="6801", output_bearing="6806",
        output_bearing_fitted=True,
        motor_frame="NEMA 23 (8mm)", motor_kind=MotorKind.STEPPER,
        motor_supply_V=24.0, motor_resistance_ohm=0.9,
        motor_rated_current_A=current_A, motor_holding_torque_Nm=round(1.26 * current_A / 2.8, 3),
        motor_inductance_mH=2.5, motor_steps_per_rev=200,
        input_rpm=160.0, output_torque_Nm=1.95,
    )


def make_s2_8to1(mat: str) -> GearSpec:
    return GearSpec(
        lobes=8, pin_circle_radius=47.0, pin_radius=7.0, eccentricity=3.0,
        disc_thickness=24.0, disc_count=2, disc_gap=1.0,
        input_shaft_diameter=12.0, eccentric_cam_diameter=20.0, center_bore_diameter=26.0,
        output_bolt_circle_radius=25.0, output_pin_count=5, output_pin_diameter=12.0,
        housing_wall=6.0, end_plate_thickness=10.0,
        process=Process.FDM, profile_clearance=0.12, hole_clearance=0.15,
        disc_material=mat, pin_material="Bearing steel 100Cr6",
        housing_material=mat, shaft_material="Steel 1045",
        lubricant="Grease NLGI 2 (EP, moly)",
        ring_pins_are_rollers=True, output_pins_are_rollers=True,
        ring_pin_roller="HK1010", output_pin_roller="HK0808", cam_bearing="HK2020",
        shaft_bearing="6901", output_bearing_fitted=False,
        input_rpm=32.0, output_torque_Nm=14.5,
    )


def save_jsons(spec: GearSpec, target: Path, mat_slug: str) -> None:
    (target / f"design_{mat_slug}.json").write_text(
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


def main() -> None:
    register_custom_hardware()
    root = Path(__file__).resolve().parent

    # Full exports for the two unique geometry architectures (#1 and #3)
    full_exports = [
        (root / "01_BEST_4x10_PA-CF" / "stage1_4to1", make_s1_4to1("PA-CF (PA6-CF)", 2.2), "pa_cf"),
        (root / "01_BEST_4x10_PA-CF" / "stage2_10to1", make_s2_10to1("PA-CF (PA6-CF)"), "pa_cf"),
        (root / "03_5x8_PA-CF" / "stage1_5to1", make_s1_5to1("PA-CF (PA6-CF)", 2.2), "pa_cf"),
        (root / "03_5x8_PA-CF" / "stage2_8to1", make_s2_8to1("PA-CF (PA6-CF)"), "pa_cf"),
    ]
    for target, spec, slug in full_exports:
        a = analyse(spec)
        assert a.report.ok, f"{target} failed checks: {a.report.errors}"
        write_bundle(spec, target)
        save_jsons(spec, target, slug)

    # Material-refreshed copies (#2, #4, #6) + hybrid (#5)
    derived = [
        (root / "01_BEST_4x10_PA-CF" / "stage1_4to1", root / "02_4x10_PET-CF_annealed" / "stage1_4to1", make_s1_4to1("PET-CF (annealed)", 2.2), "pet_cf"),
        (root / "01_BEST_4x10_PA-CF" / "stage2_10to1", root / "02_4x10_PET-CF_annealed" / "stage2_10to1", make_s2_10to1("PET-CF (annealed)"), "pet_cf"),
        (root / "03_5x8_PA-CF" / "stage1_5to1", root / "04_5x8_PET-CF_annealed" / "stage1_5to1", make_s1_5to1("PET-CF (annealed)", 2.2), "pet_cf"),
        (root / "03_5x8_PA-CF" / "stage2_8to1", root / "04_5x8_PET-CF_annealed" / "stage2_8to1", make_s2_8to1("PET-CF (annealed)"), "pet_cf"),
        (root / "01_BEST_4x10_PA-CF" / "stage1_4to1", root / "06_4x10_ABS-CF_budget_reference" / "stage1_4to1", make_s1_4to1("ABS-CF", 2.0), "abs_cf"),
        (root / "01_BEST_4x10_PA-CF" / "stage2_10to1", root / "06_4x10_ABS-CF_budget_reference" / "stage2_10to1", make_s2_10to1("ABS-CF"), "abs_cf"),
    ]
    for src, dst, spec, slug in derived:
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(src, dst)
        for old in dst.glob("design_*.json"):
            old.unlink()
        write_bundle(spec, dst, groups={"data"})
        save_jsons(spec, dst, slug)

    h_dst = root / "05_HYBRID_COTS_5to1_Planetary_plus_8to1_PA-CF" / "stage2_8to1"
    if h_dst.exists():
        shutil.rmtree(h_dst)
    shutil.copytree(root / "03_5x8_PA-CF" / "stage2_8to1", h_dst)
    print("All 6 ranked variants exported successfully.")


if __name__ == "__main__":
    main()
