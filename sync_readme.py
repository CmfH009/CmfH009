#!/usr/bin/env python3
# -*- coding: utf-8 -*-

r"""
GitHub Profile README Synchronizer
Reads active repo milestones from C:\AgyHut\projects (or C:\AgyHut\projects) and
updates CmfH009/README.md idempotently with live repository pulse telemetry.
"""

import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

# Add system scripts for profile_extensions
for candidate in (Path("C:/AgyHut/system/scripts"), Path("C:/AgyHut/system/scripts")):
    if candidate.exists() and str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

from profile_extensions import (  # noqa: E402
    format_pulse_markdown_section,
    get_active_repo_milestones,
    get_system_telemetry,
)


def _default_readme_path() -> Path:
    local_readme = Path(__file__).resolve().parent / "README.md"
    if local_readme.exists():
        return local_readme
    for candidate in (
        Path("C:/AgyHut/projects/CmfH009/README.md"),
        Path("C:/AgyHut/projects/CmfH009/README.md"),
    ):
        if candidate.exists():
            return candidate
    return local_readme


def upsert_pulse_section(
    existing_content: str,
    repos: List[Dict[str, Any]],
    telemetry: Dict[str, Any],
) -> str:
    """Idempotently inserts or refreshes the Active Repository Pulse section."""
    pulse_block = format_pulse_markdown_section(repos, telemetry).rstrip() + "\n"
    section_header = "## 📡 Active Repository Pulse & Real-Time Telemetry"

    if section_header in existing_content:
        pattern = re.compile(
            rf"{re.escape(section_header)}.*?(?=\n---|\n## |\Z)",
            re.DOTALL,
        )
        return pattern.sub(lambda _: pulse_block, existing_content, count=1)

    telemetry_marker = "## 📊 Live GitHub Telemetry"
    if telemetry_marker in existing_content:
        return existing_content.replace(
            telemetry_marker,
            pulse_block + "\n---\n\n" + telemetry_marker,
            1,
        )

    return existing_content.rstrip() + "\n\n---\n\n" + pulse_block


def sync_github_profile_readme(
    readme_path: Optional[Path] = None,
    projects_dir: Optional[Path] = None,
    repos: Optional[List[Dict[str, Any]]] = None,
    telemetry: Optional[Dict[str, Any]] = None,
) -> bool:
    """Synchronizes active repository milestones and telemetry into README.md."""
    target_path = Path(readme_path) if readme_path is not None else _default_readme_path()
    if not target_path.exists():
        print(f"Error: {target_path} not found.")
        return False

    active_repos = repos if repos is not None else get_active_repo_milestones(projects_dir)
    sys_telemetry = telemetry if telemetry is not None else get_system_telemetry()

    existing = target_path.read_text(encoding="utf-8")
    updated = upsert_pulse_section(existing, active_repos, sys_telemetry)

    tmp_path = target_path.with_name(f"{target_path.name}.tmp.{os.getpid()}")
    tmp_path.write_text(updated, encoding="utf-8")
    os.replace(tmp_path, target_path)

    print(f"Synced {len(active_repos)} projects to {target_path}.")
    return True


if __name__ == "__main__":
    raise SystemExit(0 if sync_github_profile_readme() else 1)
