from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

from scripts import validate_methodology as validator


ROOT = Path(__file__).resolve().parents[1]


class MethodologyContractTests(unittest.TestCase):
    def test_distribution_contract_has_no_errors(self) -> None:
        self.assertEqual([], validator.validate(ROOT))

    def test_change_rigor_and_adoption_context_are_independent(self) -> None:
        method = (ROOT / "DEVELOPMENT_METHODOLOGY.md").read_text(encoding="utf-8")
        self.assertIn("## Two independent classification axes", method)
        self.assertIn("Adoption context is not a maturity score", method)
        for rigor in ("`L1`", "`L2`", "`L3`"):
            self.assertIn(rigor, method)
        for context in ("`independent`", "`team`", "`governed`"):
            self.assertIn(context, method)

    def test_mainline_method_defines_proportional_work_package_authority(self) -> None:
        method = (ROOT / "DEVELOPMENT_METHODOLOGY.md").read_text(encoding="utf-8")
        self.assertIn(f"**Version:** {validator.MAINLINE_METHOD_VERSION}", method)
        self.assertIn("Amendment materiality and candidate lifecycle", method)
        self.assertIn("Review boundary and evidence identity", method)
        self.assertIn("Gate multiplication", method)
        self.assertIn("ordinary local commit", method)

    def test_portable_profile_does_not_require_integrations(self) -> None:
        profile = (ROOT / "profiles/saed-standalone.yaml").read_text(encoding="utf-8")
        self.assertIn("profile_id: saed-standalone", profile)
        self.assertIn("integrations_required: false", profile)
        self.assertIn("standalone_path_required: true", profile)

    def test_mainline_allowlist_is_exact(self) -> None:
        allowlist = json.loads(
            (ROOT / "release/mainline-allowlist.json").read_text(encoding="utf-8")
        )
        self.assertEqual(validator.distribution_files(ROOT), allowlist["files"])
        self.assertEqual("unreleased", allowlist["status"])

    def test_publication_manifest_matches_the_tagged_tree_when_available(self) -> None:
        manifest = json.loads(
            (ROOT / "release/publication-manifest.json").read_text(encoding="utf-8")
        )
        self.assertNotIn("docs/assets/saed-overview.svg", manifest["files"])
        self.assertNotIn(
            "docs/decisions/0003-separate-tagged-and-mainline-inventories.md",
            manifest["files"],
        )
        self.assertNotIn("release/mainline-allowlist.json", manifest["files"])
        tagged = validator.tagged_distribution_files(ROOT)
        if tagged is None:
            self.skipTest("tagged Git tree is not available in this checkout")
        self.assertEqual(tagged, manifest["files"])

    def test_license_is_the_unmodified_official_apache_2_0_text(self) -> None:
        license_bytes = (ROOT / "LICENSE").read_bytes()
        self.assertEqual(
            validator.LICENSE_SHA256,
            hashlib.sha256(license_bytes).hexdigest(),
        )
        self.assertIn(b"5. Submission of Contributions.", license_bytes)
        self.assertIn(b"6. Trademarks.", license_bytes)

    def test_rights_metadata_matches_the_selected_repository_posture(self) -> None:
        manifest = json.loads(
            (ROOT / "release/publication-manifest.json").read_text(encoding="utf-8")
        )
        self.assertEqual(validator.EXPECTED_RIGHTS, manifest["rights"])
        decision = (ROOT / "LICENSE_DECISION.md").read_text(encoding="utf-8")
        contributing = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
        self.assertIn("whole Spec-Anchored", decision)
        self.assertIn("Apache-2.0 Section 5", decision)
        self.assertIn("Apache-2.0 Section 6", decision)
        self.assertIn("Under\nSection 5", contributing)

    def test_distribution_has_no_notice_or_per_file_license_headers(self) -> None:
        for notice_name in ("NOTICE", "NOTICE.md", "NOTICE.txt"):
            self.assertFalse((ROOT / notice_name).exists())
        for relative in validator.distribution_files(ROOT):
            if relative == "LICENSE":
                continue
            path = ROOT / relative
            text = path.read_text(encoding="utf-8")
            header_region = "\n".join(text.splitlines()[:25])
            for marker in validator.PER_FILE_LICENSE_HEADER_MARKERS:
                with self.subTest(path=relative, marker=marker):
                    self.assertNotIn(marker, header_region)

    def test_sanitizer_detects_common_private_identifiers(self) -> None:
        unix_home = "/" + "Users" + "/example/work/project"
        local_file = "file" + ":///tmp/example"
        email = "maintainer" + "@" + "example.com"
        sample = "\n".join((unix_home, local_file, email))
        issues = validator.sanitation_issues("sample.md", sample)
        labels = "\n".join(issues)
        self.assertIn("absolute user-home path", labels)
        self.assertIn("file URL", labels)
        self.assertIn("email address", labels)

    def test_release_version_is_consistent(self) -> None:
        manifest = json.loads(
            (ROOT / "release/publication-manifest.json").read_text(encoding="utf-8")
        )
        self.assertEqual("1.2", manifest["release"]["method_version"])
        self.assertEqual("1.2.1", manifest["release"]["source_version"])
        self.assertEqual("v1.2.1", manifest["release"]["tag"])
        self.assertEqual("released", manifest["release"]["status"])
        self.assertEqual("saed-standalone", manifest["release"]["profile_id"])

    def test_release_source_is_closed_not_a_candidate(self) -> None:
        status = (ROOT / "docs/STATUS.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        checklist = (ROOT / "release/RELEASE_CHECKLIST.md").read_text(
            encoding="utf-8"
        )
        for text in (status, readme):
            self.assertIn("v1.2.1", text)
            self.assertNotIn("release candidate", text.lower())
        self.assertNotIn("- [ ]", checklist)


if __name__ == "__main__":
    unittest.main()
