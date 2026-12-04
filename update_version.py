#!/usr/bin/env python3
"""
=============================================================================
 Gym Management System - Version Upgrade Automation Script
 HS Services Agency (Product Code: GYM_MGMT)
=============================================================================
Updates the version number across project files before release:
  1. Gym-Management-System release/version.json
  2. Gym-Management-System release/README.md
  3. package.json (root project, if present)
  4. installer/GymManagementSystem_Setup.iss (Inno Setup script, if present)
  5. releases/version.json (if present)
  6. README.md (root project, if present)
  7. version.env (root project, if present)

Usage:
  - Double click `update_version.bat`
  - Or run: python update_version.py
  - Or pass via CLI: python update_version.py 1.0.1
  - Or bump:         python update_version.py --patch / --minor / --major
=============================================================================
"""

import sys
import os
import re
import json
import hashlib
from datetime import datetime, timezone
from pathlib import Path

# Enable VT100 escape sequences on Windows console
os.system("")

# ─────────────────────────────────────────────────────────────────────────────
# OPTIONAL: You can set NEW_VERSION here directly and run `python update_version.py`
# ─────────────────────────────────────────────────────────────────────────────
NEW_VERSION = None


class Colors:
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RESET = "\033[0m"


def print_header():
    print(f"{Colors.RED}{Colors.BOLD}")
    print("=" * 70)
    print("  🏋️ GYM MANAGEMENT SYSTEM — CENTRAL VERSION UPGRADE SCRIPT")
    print("  HS Services Agency Desktop SaaS (Product Code: GYM_MGMT)")
    print("=" * 70)
    print(f"{Colors.RESET}")


def find_directories():
    """Locate release directory and root project directory."""
    script_dir = Path(__file__).resolve().parent

    # Determine if script is in 'Gym-Management-System release' or 'installer' or root
    if script_dir.name == "Gym-Management-System release":
        release_dir = script_dir
        root_dir = script_dir.parent
    elif script_dir.name == "installer":
        root_dir = script_dir.parent
        release_dir = root_dir / "Gym-Management-System release"
    else:
        root_dir = script_dir
        release_dir = script_dir / "Gym-Management-System release"

    return root_dir, release_dir


def clean_version(ver: str) -> str:
    """Normalize version string (strip whitespace and leading 'v'/'V')."""
    ver = ver.strip()
    if ver.lower().startswith("v"):
        ver = ver[1:].strip()
    return ver


def parse_semver(ver: str):
    """Parse major, minor, patch ints."""
    clean = clean_version(ver)
    parts = clean.split(".")
    major = int(parts[0]) if len(parts) > 0 and parts[0].isdigit() else 1
    minor = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 0
    patch = int(parts[2]) if len(parts) > 2 and parts[2].isdigit() else 0
    return major, minor, patch


def bump_version(current_ver: str, bump_type: str) -> str:
    """Calculate bumped version."""
    major, minor, patch = parse_semver(current_ver)
    bump_type = bump_type.lower()
    if bump_type in ("patch", "p"):
        return f"{major}.{minor}.{patch + 1}"
    elif bump_type in ("minor", "m"):
        return f"{major}.{minor + 1}.0"
    elif bump_type in ("major", "maj"):
        return f"{major + 1}.0.0"
    raise ValueError(f"Unknown bump type: {bump_type}")


def get_current_version(root_dir: Path, release_dir: Path) -> str:
    """Read current version from version.json, package.json, or version.env."""
    # 1. Check release_dir / version.json
    rel_json = release_dir / "version.json"
    if rel_json.exists():
        try:
            data = json.loads(rel_json.read_text(encoding="utf-8-sig"))
            if "version" in data and data["version"]:
                return clean_version(data["version"])
        except Exception:
            pass

    # 2. Check root_dir / package.json
    pkg_json = root_dir / "package.json"
    if pkg_json.exists():
        try:
            data = json.loads(pkg_json.read_text(encoding="utf-8-sig"))
            if "version" in data and data["version"]:
                return clean_version(data["version"])
        except Exception:
            pass

    # 3. Check version.env
    env_file = root_dir / "version.env"
    if env_file.exists():
        content = env_file.read_text(encoding="utf-8").strip()
        if content:
            return clean_version(content)

    return "1.0.0"


def update_file_regex(file_path: Path, pattern: str, replacement: str, desc: str) -> bool:
    """Safely apply a regex substitution on a file if it exists."""
    if not file_path.exists():
        return False

    original = file_path.read_text(encoding="utf-8")
    new_content, count = re.subn(pattern, replacement, original)
    if count > 0:
        file_path.write_text(new_content, encoding="utf-8")
        print(f"  {Colors.GREEN}✓ {desc} -> {file_path.name}{Colors.RESET}")
        return True
    else:
        print(f"  {Colors.DIM}• Pattern already up to date: {file_path.name}{Colors.RESET}")
        return False


def compute_sha256(file_path: Path) -> str:
    """Compute SHA-256 hash of a file."""
    if not file_path.exists():
        return ""
    hasher = hashlib.sha256()
    with open(file_path, "rb") as f:
        while chunk := f.read(65536):
            hasher.update(chunk)
    return hasher.hexdigest()


def update_all_files(root_dir: Path, release_dir: Path, new_ver: str, old_ver: str):
    """Update all project files with new semantic version."""
    print(f"\n{Colors.CYAN}[*] Upgrading Gym Management System from v{old_ver} -> v{new_ver}...{Colors.RESET}\n")
    today_str = datetime.now().strftime("%Y-%m-%d")
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    setup_file_name = f"GymManagementSystem_Setup_v{new_ver}.exe"
    installer_path = release_dir / setup_file_name

    # Check if old setup executable exists in release folder and can be renamed
    old_installer_path = release_dir / f"GymManagementSystem_Setup_v{old_ver}.exe"
    if old_installer_path.exists() and not installer_path.exists():
        if sys.stdin.isatty() and len(sys.argv) <= 1:
            print(f"  {Colors.YELLOW}Found existing installer: {old_installer_path.name}")
            try:
                choice = input(f"  Rename {old_installer_path.name} to {setup_file_name}? (Y/n): ").strip().lower()
                if choice in ("", "y", "yes"):
                    old_installer_path.rename(installer_path)
                    print(f"  {Colors.GREEN}✓ Renamed installer to {setup_file_name}{Colors.RESET}")
            except Exception as e:
                print(f"  {Colors.DIM}  (Could not rename installer: {e}){Colors.RESET}")

    sha256_hash = compute_sha256(installer_path) if installer_path.exists() else ""
    size_bytes = installer_path.stat().st_size if installer_path.exists() else 0

    # 1. Update release_dir / version.json
    rel_json_path = release_dir / "version.json"
    if rel_json_path.exists():
        try:
            data = json.loads(rel_json_path.read_text(encoding="utf-8-sig"))
            data["version"] = new_ver
            data["releaseDate"] = today_str
            data["setupFileName"] = setup_file_name
            if sha256_hash:
                data["sha256"] = sha256_hash
                data["sha256Hash"] = sha256_hash
                data["sizeBytes"] = size_bytes
            if "publishedAt" in data:
                data["publishedAt"] = now_utc
            if "downloadUrl" in data:
                data["downloadUrl"] = re.sub(
                    r'GymManagementSystem_Setup_v[\d\.]+\.exe',
                    setup_file_name,
                    data["downloadUrl"]
                )
            rel_json_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
            print(f"  {Colors.GREEN}✓ Updated release/version.json -> v{new_ver}{Colors.RESET}")
        except Exception as e:
            print(f"  {Colors.YELLOW}⚠ Could not update release/version.json: {e}{Colors.RESET}")

    # 2. Update releases/version.json (root repo, if present)
    root_rel_json = root_dir / "releases" / "version.json"
    if root_rel_json.exists() and rel_json_path.exists():
        try:
            root_rel_json.write_text(rel_json_path.read_text(encoding="utf-8"), encoding="utf-8")
            print(f"  {Colors.GREEN}✓ Updated releases/version.json{Colors.RESET}")
        except Exception:
            pass

    # 3. Update release_dir / README.md
    rel_readme_path = release_dir / "README.md"
    if rel_readme_path.exists():
        update_file_regex(
            rel_readme_path,
            r'Release-v[\d\.]+-red\.svg',
            f'Release-v{new_ver}-red.svg',
            "Release badge in release/README.md"
        )
        update_file_regex(
            rel_readme_path,
            r'GymManagementSystem_Setup_v[\d\.]+\.exe',
            setup_file_name,
            "Installer filename in release/README.md"
        )
        update_file_regex(
            rel_readme_path,
            r'(\|\s*`GymManagementSystem_Setup_v[\d\.]+\.exe`\s*\|\s*`)[\d\.]+(`)',
            rf'\g<1>{new_ver}\g<2>',
            "Version column in release/README.md table"
        )
        update_file_regex(
            rel_readme_path,
            r'(What\'s New in v)[\d\.]+',
            rf'\g<1>{new_ver}',
            "Changelog section in release/README.md"
        )
        if sha256_hash:
            update_file_regex(
                rel_readme_path,
                r'\|\s*[a-fA-F0-9]{64}\s*\|',
                f'| `{sha256_hash}` |',
                "SHA-256 hash table in release/README.md"
            )
            update_file_regex(
                rel_readme_path,
                r'[A-F0-9]{64}',
                sha256_hash.upper(),
                "PowerShell check hash in release/README.md"
            )

    # 4. Update root package.json (if present)
    pkg_json_path = root_dir / "package.json"
    if pkg_json_path.exists():
        try:
            pkg_data = json.loads(pkg_json_path.read_text(encoding="utf-8-sig"))
            pkg_data["version"] = new_ver
            pkg_json_path.write_text(json.dumps(pkg_data, indent=2), encoding="utf-8")
            print(f"  {Colors.GREEN}✓ Updated package.json -> {new_ver}{Colors.RESET}")
        except Exception as e:
            print(f"  {Colors.YELLOW}⚠ Could not update package.json: {e}{Colors.RESET}")

    # 5. Update installer/GymManagementSystem_Setup.iss (if present)
    iss_path = root_dir / "installer" / "GymManagementSystem_Setup.iss"
    if iss_path.exists():
        update_file_regex(
            iss_path,
            r'(#define\s+MyAppVersion\s+)"[^"]+"',
            rf'\g<1>"{new_ver}"',
            "Inno Setup (#define MyAppVersion)"
        )

    # 6. Update root README.md (if present)
    root_readme_path = root_dir / "README.md"
    if root_readme_path.exists():
        update_file_regex(
            root_readme_path,
            r'version-[\d\.]+-red\.svg',
            f'version-{new_ver}-red.svg',
            "Version badge in root README.md"
        )
        update_file_regex(
            root_readme_path,
            r'GymManagementSystem_Setup_v[\d\.]+\.exe',
            setup_file_name,
            "Setup filename in root README.md"
        )

    # 7. Update version.env (if present or create for consistency)
    env_path = root_dir / "version.env"
    try:
        env_path.write_text(new_ver, encoding="utf-8")
        print(f"  {Colors.GREEN}✓ Updated version.env -> {new_ver}{Colors.RESET}")
    except Exception:
        pass


def main():
    print_header()
    root_dir, release_dir = find_directories()
    current_ver = get_current_version(root_dir, release_dir)

    print(f"Current Configured Version: {Colors.BOLD}{Colors.YELLOW}v{current_ver}{Colors.RESET}\n")

    target_ver = None

    # Check 1: Command Line Argument
    if len(sys.argv) > 1:
        arg = sys.argv[1].strip()
        if arg in ("--patch", "-p", "patch"):
            target_ver = bump_version(current_ver, "patch")
        elif arg in ("--minor", "-m", "minor"):
            target_ver = bump_version(current_ver, "minor")
        elif arg in ("--major", "-maj", "major"):
            target_ver = bump_version(current_ver, "major")
        else:
            target_ver = clean_version(arg)

    # Check 2: Hardcoded NEW_VERSION in file
    elif NEW_VERSION and isinstance(NEW_VERSION, str) and NEW_VERSION.strip():
        target_ver = clean_version(NEW_VERSION)
        print(f"Using NEW_VERSION configured in script: {Colors.GREEN}{target_ver}{Colors.RESET}")

    # Check 3: Interactive Prompt
    else:
        patch_ver = bump_version(current_ver, "patch")
        minor_ver = bump_version(current_ver, "minor")
        major_ver = bump_version(current_ver, "major")

        print("Select version upgrade option:")
        print(f"  [1] Patch bump:  {Colors.GREEN}v{patch_ver}{Colors.RESET} (Bug fixes & small improvements)")
        print(f"  [2] Minor bump:  {Colors.CYAN}v{minor_ver}{Colors.RESET} (New features & enhancements)")
        print(f"  [3] Major bump:  {Colors.YELLOW}v{major_ver}{Colors.RESET} (Major release / architectural update)")
        print(f"  [4] Custom input (Type any semantic version)")
        print()

        try:
            choice = input(f"Enter choice [1-4] or version directly (Default: 1 -> v{patch_ver}): ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nAborted.")
            sys.exit(0)

        if not choice or choice == "1":
            target_ver = patch_ver
        elif choice == "2":
            target_ver = minor_ver
        elif choice == "3":
            target_ver = major_ver
        elif choice == "4":
            custom = input("Enter custom version (e.g. 1.0.1): ").strip()
            target_ver = clean_version(custom)
        else:
            target_ver = clean_version(choice)

    if not target_ver or not re.match(r'^\d+\.\d+(\.\d+)?$', target_ver):
        print(f"\n{Colors.RED}❌ Error: Invalid semantic version '{target_ver}'. Format must be X.Y.Z{Colors.RESET}")
        sys.exit(1)

    # Perform updates
    update_all_files(root_dir, release_dir, target_ver, current_ver)

    print(f"\n{Colors.GREEN}{Colors.BOLD}{'=' * 70}")
    print(f"  🎉 VERSION SUCCESSFULLY UPGRADED TO v{target_ver}!")
    print(f"{'=' * 70}{Colors.RESET}\n")
    print(f"Next Steps before releasing:")
    print(f"  1. Run {Colors.CYAN}installer/release.bat{Colors.RESET} to build new setup executable.")
    print(f"  2. Or compile with Inno Setup: {Colors.CYAN}GymManagementSystem_Setup.iss{Colors.RESET}")
    print(f"  3. Commit and push the new release to GitHub.\n")


if __name__ == "__main__":
    main()
