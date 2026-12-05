# SPDX-FileCopyrightText: EPICpy | Copyright (c) 2022-2026 Travis L. Seymour, PhD <nogard@ucsc.edu>
# SPDX-License-Identifier: GPL-3.0-or-later

import argparse

from rich.console import Console

from epicpy.launcher.launcher import launcher_exists, remove_launcher

_console = Console()


def do_cleanup(app_name: str) -> int:
    """Remove app launcher/shortcut for the current OS. Return 0 on success."""
    try:
        if launcher_exists(app_name):
            remove_launcher(app_name, app_name)
            _console.print(f"[green]Removed launcher for '{app_name}'.[/green]")
        else:
            _console.print(f"[yellow]No launcher found for '{app_name}'.[/yellow]")
        return 0
    except Exception as e:
        _console.print(f"[red]Unable to cleanup application launcher:[/red] {e}")
        return 1


def build_parser(__version__: str | None = None) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="epicpy", description="EPICpy command-line interface")
    if __version__ is not None:
        parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")

    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable debug mode (sets EPICPY_DEBUG=1 for this process).",
    )

    subparsers = parser.add_subparsers(dest="command", metavar="<command>")

    # cleanup subcommand
    p_clean = subparsers.add_parser("cleanup", help="Remove application launcher/shortcut.")
    p_clean.add_argument(
        "--name",
        default="EPICpy",
        help="Application name used by the launcher/shortcut (default: %(default)s).",
    )

    return parser
