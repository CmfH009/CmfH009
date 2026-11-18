import importlib.util
from pathlib import Path


def _load_sync_readme():
    mod_path = Path(__file__).resolve().parent.parent / "sync_readme.py"
    spec = importlib.util.spec_from_file_location("sync_readme", mod_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_sync_readme_updates_target_markdown_idempotently(tmp_path):
    sync_readme = _load_sync_readme()
    readme = tmp_path / "README.md"
    readme.write_text(
        "# Profile\n\n## 🌌 High-Impact Ecosystem Showcases\n\n### Canine Sanctuary\n\n## 📊 Live GitHub Telemetry\n",
        encoding="utf-8",
    )

    repos = [
        {
            "name": "canine-sanctuary",
            "branch": "main",
            "commit": "5af1c2c",
            "summary": "perf(shaders): warm up GLBs",
            "date": "2026-11-18",
            "status": "clean",
        }
    ]
    telemetry = {
        "os_version": "Windows 11",
        "cpu_cores": 8,
        "disk_space": {"C:\\": {"free_gb": 100.0, "free_pct": 25.0}},
        "timestamp": "2026-11-18 15:20:00",
    }

    ok = sync_readme.sync_github_profile_readme(
        readme_path=readme,
        repos=repos,
        telemetry=telemetry,
    )
    assert ok is True
    updated = readme.read_text(encoding="utf-8")
    assert "## 📡 Active Repository Pulse & Real-Time Telemetry" in updated
    assert "canine-sanctuary" in updated
    assert "## 📊 Live GitHub Telemetry" in updated

    # Idempotent second run should not duplicate the pulse header
    ok2 = sync_readme.sync_github_profile_readme(
        readme_path=readme,
        repos=repos,
        telemetry={**telemetry, "timestamp": "2026-11-18 15:25:00"},
    )
    assert ok2 is True
    updated2 = readme.read_text(encoding="utf-8")
    assert updated2.count("## 📡 Active Repository Pulse & Real-Time Telemetry") == 1
    assert "2026-11-18 15:25:00" in updated2


def test_sync_readme_returns_false_when_missing(tmp_path):
    sync_readme = _load_sync_readme()
    missing = tmp_path / "NO_README.md"
    assert sync_readme.sync_github_profile_readme(readme_path=missing) is False
