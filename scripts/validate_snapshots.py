"""Fail a build before invalid committed client snapshots reach production."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from blueprints.launcher import LEGACY_R_USER_AGENT, launcher_manifest
from blueprints.launcher_project import PROJECT_LOCALES, launcher_project_snapshot
from blueprints.launcher_release import _wire, launcher_release_manifest
from blueprints.version import get_version_info
from utils.json_data import load_json_file


def main():
    get_version_info()
    launcher_manifest()
    launcher_manifest(user_agent=LEGACY_R_USER_AGENT)
    launcher_project_snapshot()
    for filename in PROJECT_LOCALES.values():
        launcher_project_snapshot(filename)
    _wire(launcher_release_manifest(strict_delivery=True))
    # The featured catalog was intentionally removed; it is not a required
    # deployment snapshot. Its legacy endpoints retain their fail-closed behavior.
    sponsors = load_json_file("sponsors.json")
    names = sponsors.get("sponsors") if isinstance(sponsors, dict) else sponsors
    if not isinstance(names, list) or any(not isinstance(name, str) for name in names):
        raise ValueError("Invalid sponsors snapshot")
    print("Validated DIY version, launcher notifications, launcher project, stable launcher release and sponsors snapshots.")


if __name__ == "__main__":
    main()
