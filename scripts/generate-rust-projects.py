#!/usr/bin/env python3
import json
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SETTINGS = ROOT / ".vscode" / "settings.json"

IGNORED_DIRS = {
    ".git", ".vscode", ".idea", "target",
    "node_modules", ".venv", "vendor"
}


def discover_manifests():
    """Recursively find Cargo.toml files."""
    manifests = []

    for path in ROOT.rglob("Cargo.toml"):
        relative = path.relative_to(ROOT)

        if any(part in IGNORED_DIRS for part in relative.parts):
            continue

        manifests.append(path)

    return sorted(manifests)


def discover_workspaces():
    """Use Cargo metadata to resolve actual workspace roots."""
    roots = set()
    manifests = discover_manifests()

    for manifest in manifests:
        try:
            result = subprocess.run(
                [
                    "cargo", "metadata",
                    "--no-deps",
                    "--format-version", "1",
                    "--manifest-path", str(manifest),
                ],
                capture_output=True,
                text=True,
                timeout=30,
            )

            if result.returncode == 0:
                metadata = json.loads(result.stdout)
                workspace_root = Path(metadata["workspace_root"])
                roots.add((workspace_root / "Cargo.toml").resolve())
                continue

            # Fallback: preserve explicitly declared workspace roots.
            with manifest.open("rb") as file:
                config = tomllib.load(file)

            if "workspace" in config:
                roots.add(manifest.resolve())

            print(
                f"[WARN] Cannot inspect {manifest.relative_to(ROOT)}",
                file=sys.stderr,
            )
            print(result.stderr.strip(), file=sys.stderr)

        except (OSError, ValueError, subprocess.TimeoutExpired) as error:
            print(f"[WARN] {manifest}: {error}", file=sys.stderr)

    return sorted(roots)


def update_settings(workspaces):
    SETTINGS.parent.mkdir(parents=True, exist_ok=True)

    settings = {}

    if SETTINGS.exists():
        try:
            settings = json.loads(SETTINGS.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print(
                "[ERROR] settings.json contains JSONC comments "
                "or invalid JSON. Refusing to overwrite it."
            )
            sys.exit(1)

    settings["rust-analyzer.linkedProjects"] = [
        "./" + path.relative_to(ROOT).as_posix()
        for path in workspaces
    ]

    SETTINGS.write_text(
        json.dumps(settings, indent=4, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def main():
    print(f"Scanning: {ROOT}")

    workspaces = discover_workspaces()
    update_settings(workspaces)

    print(f"\nDiscovered {len(workspaces)} Cargo workspace(s):")

    for workspace in workspaces:
        print(f"  + {workspace.relative_to(ROOT)}")

    print(f"\nUpdated: {SETTINGS.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
