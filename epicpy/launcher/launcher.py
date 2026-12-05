# SPDX-FileCopyrightText: EPICpy | Copyright (c) 2022-2026 Travis L. Seymour, PhD <nogard@ucsc.edu>
# SPDX-License-Identifier: GPL-3.0-or-later

"""
Unified cross-platform launcher management using pyapplauncher.
Handles creation and removal of application launchers on Linux, macOS, and Windows.
"""

from importlib.resources import as_file, files
from pathlib import Path

import pyapplauncher


def _find_app_icon() -> Path | None:
    """Finds the icon file from the installed epicpy package resources."""
    try:
        icon_resource = files("epicpy").joinpath("resources", "images", "appicon", "icon_256.png")
        with as_file(icon_resource) as icon_path:
            if icon_path.is_file():
                return Path(icon_path).resolve()
    except Exception:
        pass
    return None


def launcher_exists(app_name: str) -> bool:
    """Check if a launcher exists for the given application name."""
    return pyapplauncher.is_installed(app_name)


def create_launcher(app_name: str, app_title: str | None = None) -> None:
    """
    Create a launcher for the application.

    Args:
        app_name: The command/executable name (e.g., "epicpy")
        app_title: Display name for the launcher (e.g., "EPICpy"). Defaults to app_name.
    """
    icon_path = _find_app_icon()
    if icon_path is None:
        print(f"Warning: Could not find icon for '{app_name}'. Launcher may have no icon.")
        return

    display_name = app_title if app_title else app_name
    pyapplauncher.install(display_name, icon=icon_path)
    print(f"'{display_name}' added to application launcher.")


def remove_launcher(app_name: str, app_title: str | None = None) -> None:
    """
    Remove the launcher for the application.

    Args:
        app_name: The command/executable name (not used by pyapplauncher, kept for API compatibility)
        app_title: Display name used when the launcher was created. Defaults to app_name.
    """
    display_name = app_title if app_title else app_name
    if pyapplauncher.remove(display_name):
        print(f"Removed launcher for '{display_name}'.")
    else:
        print(f"No launcher found for '{display_name}', skipping removal.")
