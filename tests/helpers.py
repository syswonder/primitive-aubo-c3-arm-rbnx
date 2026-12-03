# SPDX-License-Identifier: MulanPSL-2.0
"""Shared fixtures: a manual clock and a simulator-backed C3 configuration."""

from __future__ import annotations

from aubo_arm.settings import Settings

# Table-facing ready joints on an aubo_C3 with zero TCP offset.
CELL_JOINTS = [-1.5108235, 0.1564878, 1.9066051, 0.1793210, 1.5707963, -1.2100272]
# The flange TCP pose at those joints.
CELL_TCP = [-0.1000000, -0.3200000, 0.2800000, -3.1415926, 0.0, 1.2700000]


class Clock:
    """Monotonic clock that only moves when a test advances it."""

    def __init__(self):
        self.now = 1000.0

    def __call__(self):
        return self.now

    def advance(self, seconds):
        self.now += seconds


def config(**overrides):
    """A valid simulator configuration with motion enabled."""
    cfg = {
        "transport": "sim",
        "expected_model": "aubo_C3",
        "joint_names": ["shoulder_joint", "upperArm_joint", "foreArm_joint",
                        "wrist1_joint", "wrist2_joint", "wrist3_joint"],
        "workspace": {"min": [-0.45, -0.55, 0.05], "max": [0.20, 0.0, 0.50]},
        "motion_enabled": True,
        "linear_speed_m_s": 0.05,
        "sim": {"initial_joints": CELL_JOINTS},
        "max_sample_age_s": 5.0,
    }
    cfg.update(overrides)
    return cfg


def settings(**overrides):
    return Settings.parse(config(**overrides))
