#!/usr/bin/env python3
"""Validate the standalone SAED public distribution without external packages."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from typing import Iterable


ROOT = Path(__file__).resolve().parents[1]
METHOD_VERSION = "1.3"
MAINLINE_METHOD_VERSION = "1.4"
SOURCE_VERSION = "1.3.0"
PUBLIC_TAG = "v1.3.0"
RELEASE_STATUS = "released"
MAINLINE_STATUS = "unreleased"
PROFILE_ID = "saed-standalone"
LICENSE_SHA256 = "cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30"
EXPECTED_RIGHTS = {
    "license_status": "selected",
    "spdx_identifier": "Apache-2.0",
    "license_file": "LICENSE",
    "scope": "whole-repository",
    "reuse_grant": True,
    "inbound_contributions": "Apache-2.0 Section 5",
    "notice_file": None,
    "per_file_headers": False,
    "trademark_grant": False,
    "authority": "LICENSE_DECISION.md",
}

REQUIRED_FILES = (
    ".editorconfig",
    ".gitattributes",
    ".github/pull_request_template.md",
    ".github/workflows/validate.yml",
    ".gitignore",
    "AGENTS.md",
    "ARCHITECTURE.md",
    "CHANGELOG.md",
    "CODE_OF_CONDUCT.md",
    "CONTRIBUTING.md",
    "DEVELOPMENT_METHODOLOGY.md",
    "GOVERNANCE.md",
    "LICENSE",
    "LICENSE_DECISION.md",
    "README.md",
    "RIGHTS.md",
    "ROADMAP.md",
    "SECURITY.md",
    "SUPPORT.md",
    "docs/ADOPTION_GUIDE.md",
    "docs/COMPARISON_BRIEF.md",
    "docs/FRAMEWORK_FIT.md",
    "docs/INTEGRATION_INTERFACES.md",
    "docs/QUICKSTART.md",
    "docs/STATUS.md",
    "docs/assets/saed-overview.svg",
    "docs/decisions/0003-separate-tagged-and-mainline-inventories.md",
    "docs/decisions/0004-proportional-work-package-verification.md",
    "docs/decisions/0005-alpha-light-parallel-delivery.md",
    "docs/evidence/CLAIM_LEDGER.md",
    "docs/evidence/SOURCE_LEDGER.md",
    "docs/evidence/WORK-PACKAGE-PROPORTIONALITY-PILOT.md",
    "profiles/SAED_ADOPTION_PROFILE.md",
    "profiles/saed-standalone.yaml",
    "release/RELEASE_CHECKLIST.md",
    "release/mainline-allowlist.json",
    "release/publication-manifest.json",
    "templates/amendment.md",
    "templates/alpha-light-feature-brief.md",
    "templates/closeout.md",
    "templates/level-1-change-note.md",
    "templates/level-2-feature-brief.md",
    "templates/level-3-structural-addendum.md",
)

REQUIRED_SECTIONS = {
    "DEVELOPMENT_METHODOLOGY.md": (
        "## The minimum standalone loop",
        "## Three independent classification dimensions",
        "### Axis A: change rigor",
        "### Axis B: adoption context",
        "### Dimension C: delivery posture",
        "## The two-loop operating model",
        "## Three levels of change rigor",
        "## Delivery postures and the alpha-light projection",
        "### Alpha-light L2",
        "### L1: bounded change",
        "### L2: feature",
        "### L3: structural / high-risk change",
        "## Delivery lifecycle",
        "### 10. Release and observe",
        "## Evidence model and proof ceiling",
        "## Status model",
        "## Parallel delivery and convergence",
        "## Adoption contexts",
        "## Adoption profile",
        "## Optional integration interfaces",
        "## Anti-bureaucracy rules",
        "## Versioning the methodology",
    ),
    "README.md": (
        "## The minimum standalone loop",
        "## Three independent dimensions",
        "## Reach alpha without importing production ceremony",
        "## Support parallel workers and agents",
        "## Standalone and integrated adoption",
        "## Status and release boundary",
    ),
    "docs/ADOPTION_GUIDE.md": (
        "## Choose the adoption context",
        "### Independent",
        "### Team",
        "### Governed",
        "## Choose the delivery posture",
        "## Configure parallel delivery only when useful",
    ),
    "docs/INTEGRATION_INTERFACES.md": (
        "## Interface principles",
        "## Authority map",
        "### Parallel execution result",
        "## Compatibility and failure behavior",
        "## Adapter ownership",
    ),
    "docs/COMPARISON_BRIEF.md": (
        "## Claim boundary",
        "## Coverage matrix",
        "## Strongest countercase",
        "## Evidence gaps and research roadmap",
    ),
    "docs/FRAMEWORK_FIT.md": (
        "## SDLC mapping",
        "## TOGAF fit",
        "## What is still a gap",
        "## A fit test",
    ),
}

IGNORED_PARTS = {".git", "__pycache__", "graphify-out", ".venv", "venv"}
IGNORED_FILES = {".DS_Store"}
MARKDOWN_LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

SANITATION_PATTERNS = (
    (
        "absolute user-home path",
        re.compile(r"/(?:" + "Users" + r"|home)/[^/\s]+(?:/|\b)", re.IGNORECASE),
    ),
    (
        "Windows user-home path",
        re.compile(r"[A-Za-z]:\\" + "Users" + r"\\[^\\\s]+(?:\\|\b)", re.IGNORECASE),
    ),
    ("file URL", re.compile(r"\bfile://", re.IGNORECASE)),
    (
        "email address",
        re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE),
    ),
    (
        "private key material",
        re.compile(r"-----BEGIN (?:RSA|OPENSSH|EC|DSA) PRIVATE KEY-----"),
    ),
    ("GitHub personal token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
)
PER_FILE_LICENSE_HEADER_MARKERS = (
    "SPDX-License-Identifier:",
    'Licensed under the Apache License, Version 2.0 (the "License");',
)


def distribution_files(root: Path = ROOT) -> list[str]:
    """Return the exact repository files eligible for the public source snapshot."""
    found: list[str] = []
    for path in root.rglob("*"):
        if not path.is_file() and not path.is_symlink():
            continue
        relative = path.relative_to(root)
        if any(part in IGNORED_PARTS for part in relative.parts):
            continue
        if relative.name in IGNORED_FILES or relative.suffix == ".pyc":
            continue
        found.append(relative.as_posix())
    return sorted(found)


def tagged_distribution_files(
    root: Path = ROOT, tag: str = PUBLIC_TAG
) -> list[str] | None:
    """Return a tagged tree when Git metadata and the requested tag are available."""
    if not (root / ".git").exists():
        return None
    try:
        result = subprocess.run(
            ["git", "-C", str(root), "ls-tree", "-r", "--name-only", tag],
            check=True,
            capture_output=True,
            text=True,
            timeout=5,
        )
    except (OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired):
        return None
    return sorted(line for line in result.stdout.splitlines() if line)


def text_files(root: Path = ROOT) -> Iterable[Path]:
    for relative in distribution_files(root):
        path = root / relative
        if path.is_symlink():
            continue
        yield path


def sanitation_issues(relative: str, text: str) -> list[str]:
    errors: list[str] = []
    for label, pattern in SANITATION_PATTERNS:
        for match in pattern.finditer(text):
            line = text.count("\n", 0, match.start()) + 1
            errors.append(f"{relative}:{line} contains {label}")
    return errors


def validate_links(root: Path, errors: list[str]) -> None:
    for path in root.rglob("*.md"):
        relative_path = path.relative_to(root)
        if any(part in IGNORED_PARTS for part in relative_path.parts):
            continue
        text = path.read_text(encoding="utf-8")
        for raw in MARKDOWN_LINK.findall(text):
            target = raw.strip().strip("<>").split("#", 1)[0]
            if not target or target.startswith(("https://", "http://", "mailto:")):
                continue
            if target.startswith("/"):
                errors.append(f"{relative_path.as_posix()} contains absolute local link: {raw}")
                continue
            resolved = (path.parent / target).resolve()
            try:
                resolved.relative_to(root.resolve())
            except ValueError:
                errors.append(f"{relative_path.as_posix()} link escapes repository: {raw}")
                continue
            if not resolved.exists():
                errors.append(f"{relative_path.as_posix()} has missing local link: {raw}")


def validate(root: Path = ROOT) -> list[str]:
    errors: list[str] = []

    for relative in REQUIRED_FILES:
        path = root / relative
        if not path.is_file() or path.is_symlink():
            errors.append(f"missing required regular file: {relative}")

    for relative, headings in REQUIRED_SECTIONS.items():
        path = root / relative
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        for heading in headings:
            if heading not in text:
                errors.append(f"{relative} is missing required section: {heading}")

    license_path = root / "LICENSE"
    if license_path.is_file() and not license_path.is_symlink():
        digest = hashlib.sha256(license_path.read_bytes()).hexdigest()
        if digest != LICENSE_SHA256:
            errors.append(
                "LICENSE does not match the pinned unmodified Apache-2.0 text "
                f"(expected SHA-256 {LICENSE_SHA256}, found {digest})"
            )

    for notice_name in ("NOTICE", "NOTICE.md", "NOTICE.txt"):
        if (root / notice_name).exists():
            errors.append(
                f"{notice_name} conflicts with the recorded no-NOTICE distribution posture"
            )

    method = root / "DEVELOPMENT_METHODOLOGY.md"
    if method.is_file():
        text = method.read_text(encoding="utf-8")
        if f"**Version:** {MAINLINE_METHOD_VERSION}" not in text:
            errors.append(
                f"mainline method does not pin version {MAINLINE_METHOD_VERSION}"
            )
        for identifier in ("INV-*", "REQ-*", "AC-*", "DEC-*", "RISK-*"):
            if f"`{identifier}`" not in text:
                errors.append(f"method is missing identifier family {identifier}")
        for value in (
            "`independent`",
            "`team`",
            "`governed`",
            "`L1`",
            "`L2`",
            "`L3`",
            "`exploration`",
            "`alpha`",
            "`beta`",
            "`operational`",
        ):
            if value not in text:
                errors.append(f"method is missing classification value {value}")

    profile = root / "profiles/saed-standalone.yaml"
    if profile.is_file():
        text = profile.read_text(encoding="utf-8")
        required_profile_lines = (
            f"profile_id: {PROFILE_ID}",
            f'version: "{MAINLINE_METHOD_VERSION}"',
            "  - independent",
            "  - team",
            "  - governed",
            "  - L1",
            "  - L2",
            "  - L3",
            "  - exploration",
            "  - alpha",
            "  - beta",
            "  - operational",
            "  delivery_posture_required: true",
            "  alpha_light_is_L2_projection: true",
            "  lane_completion_grants_decision_authority: false",
            "  integrations_required: false",
            "  standalone_path_required: true",
        )
        for line in required_profile_lines:
            if line not in text:
                errors.append(f"portable profile is missing: {line.strip()}")

    adoption_profile = root / "profiles/SAED_ADOPTION_PROFILE.md"
    if adoption_profile.is_file():
        text = adoption_profile.read_text(encoding="utf-8")
        if f"**Method version:** `{MAINLINE_METHOD_VERSION}`" not in text:
            errors.append("adoption profile template mainline method version mismatch")
        for heading in (
            "## Delivery postures and proof ceilings",
            "## Parallel delivery policy",
        ):
            if heading not in text:
                errors.append(f"adoption profile template is missing: {heading}")

    manifest_path = root / "release/publication-manifest.json"
    manifest: dict[str, object] = {}
    if manifest_path.is_file():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"invalid publication manifest: {exc}")
        else:
            if manifest.get("schema") != "saed.publication/1":
                errors.append("publication manifest schema is not saed.publication/1")
            release = manifest.get("release")
            if not isinstance(release, dict):
                errors.append("publication manifest release must be an object")
            else:
                if release.get("method_version") != METHOD_VERSION:
                    errors.append("publication manifest method version mismatch")
                if release.get("source_version") != SOURCE_VERSION:
                    errors.append("publication manifest source version mismatch")
                if release.get("tag") != PUBLIC_TAG:
                    errors.append("publication manifest tag mismatch")
                if release.get("profile_id") != PROFILE_ID:
                    errors.append("publication manifest profile ID mismatch")
                if release.get("status") != RELEASE_STATUS:
                    errors.append("publication manifest must record released status")
            rights = manifest.get("rights")
            if not isinstance(rights, dict):
                errors.append("publication manifest rights must be an object")
            else:
                if set(rights) != set(EXPECTED_RIGHTS):
                    errors.append("publication manifest rights fields do not match the selected license contract")
                for key, expected in EXPECTED_RIGHTS.items():
                    if rights.get(key) != expected:
                        errors.append(
                            f"publication manifest rights.{key} must be {expected!r}"
                        )
            listed = manifest.get("files")
            if not isinstance(listed, list) or not all(isinstance(item, str) for item in listed):
                errors.append("publication manifest files must be a string array")
            else:
                if listed != sorted(set(listed)):
                    errors.append("publication manifest files must be sorted and unique")
                tagged = tagged_distribution_files(root)
                if tagged is not None and listed != tagged:
                    errors.append(
                        f"publication manifest does not match tagged tree {PUBLIC_TAG}"
                    )

    mainline_path = root / "release/mainline-allowlist.json"
    if mainline_path.is_file():
        try:
            mainline = json.loads(mainline_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"invalid mainline allowlist: {exc}")
        else:
            if mainline.get("schema") != "saed.mainline-allowlist/1":
                errors.append("mainline allowlist schema is not saed.mainline-allowlist/1")
            base_release = mainline.get("base_release")
            if not isinstance(base_release, dict):
                errors.append("mainline allowlist base_release must be an object")
            else:
                if base_release.get("source_version") != SOURCE_VERSION:
                    errors.append("mainline allowlist base source version mismatch")
                if base_release.get("tag") != PUBLIC_TAG:
                    errors.append("mainline allowlist base tag mismatch")
            if mainline.get("status") != MAINLINE_STATUS:
                errors.append("mainline allowlist status mismatch")
            listed = mainline.get("files")
            if not isinstance(listed, list) or not all(isinstance(item, str) for item in listed):
                errors.append("mainline allowlist files must be a string array")
            else:
                actual = distribution_files(root)
                if listed != sorted(set(listed)):
                    errors.append("mainline allowlist files must be sorted and unique")
                missing = sorted(set(actual) - set(listed))
                extra = sorted(set(listed) - set(actual))
                for relative in missing:
                    errors.append(f"file is outside mainline allowlist: {relative}")
                for relative in extra:
                    errors.append(f"mainline-allowlisted file is missing: {relative}")

    status_path = root / "docs/STATUS.md"
    if status_path.is_file():
        status_text = status_path.read_text(encoding="utf-8")
        if PUBLIC_TAG not in status_text or "**Release state:** Public release" not in status_text:
            errors.append("status must identify the public release and exact source tag")
        if "release candidate" in status_text.lower():
            errors.append("status contains stale release-candidate language")

    checklist_path = root / "release/RELEASE_CHECKLIST.md"
    if checklist_path.is_file() and "- [ ]" in checklist_path.read_text(encoding="utf-8"):
        errors.append("release checklist contains unchecked items")

    for path in text_files(root):
        relative = path.relative_to(root).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"distribution file is not UTF-8 text: {relative}")
            continue
        errors.extend(sanitation_issues(relative, text))
        if relative != "LICENSE":
            header_region = "\n".join(text.splitlines()[:25])
            for marker in PER_FILE_LICENSE_HEADER_MARKERS:
                if marker in header_region:
                    errors.append(
                        f"{relative} contains a per-file license header contrary to policy"
                    )

    validate_links(root, errors)
    return errors


def main() -> int:
    errors = validate(ROOT)
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        print(f"SAED public distribution validation: FAIL ({len(errors)} error(s))")
        return 1
    print(
        "SAED public distribution validation: PASS "
        f"({len(distribution_files(ROOT))} mainline-allowlisted files inspected)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
