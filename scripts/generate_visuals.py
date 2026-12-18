"""Génère tous les livrables PNG (schémas BDD + maquettes).

Usage :
    uv run --no-project --with pillow python scripts/generate_visuals.py
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "visuals"))

from diagrams import erd, relational_schema  # noqa: E402
from pages_core import (dashboard_admin, dashboard_member, profile,  # noqa: E402
                        subscriptions, users_admin)
from pages_public import landing, login, register  # noqa: E402
from pages_sport import (booking, coaching, gym_detail, gyms,  # noqa: E402
                         planning, program_detail)
from pages_wellness import challenges, health, nutrition  # noqa: E402
from sheets import components, design_system  # noqa: E402


def main() -> None:
    for fn in (
        erd,
        relational_schema,
        landing,
        login,
        register,
        dashboard_admin,
        dashboard_member,
        users_admin,
        subscriptions,
        coaching,
        program_detail,
        planning,
        booking,
        gyms,
        gym_detail,
        challenges,
        health,
        nutrition,
        profile,
        components,
        design_system,
    ):
        fn()


if __name__ == "__main__":
    main()
