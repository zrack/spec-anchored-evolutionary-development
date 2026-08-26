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

    def test_rigor_context_and_delivery_posture_are_independent(self) -> None:
        method = (ROOT / "DEVELOPMENT_METHODOLOGY.md").read_text(encoding="utf-8")
        self.assertIn("## Three independent classification dimensions", method)
        self.assertIn("Adoption context is not a maturity score", method)
        for rigor in ("`L1`", "`L2`", "`L3`"):
            self.assertIn(rigor, method)
        for context in ("`independent`", "`team`", "`governed`"):
            self.assertIn(context, method)
        for posture in ("`exploration`", "`alpha`", "`beta`", "`operational`"):
            self.assertIn(posture, method)
        self.assertIn("Delivery posture is a proof-and-readiness boundary, not a safety waiver", method)

    def test_mainline_method_defines_proportional_work_package_authority(self) -> None:
        method = (ROOT / "DEVELOPMENT_METHODOLOGY.md").read_text(encoding="utf-8")
        self.assertIn(f"**Version:** {validator.MAINLINE_METHOD_VERSION}", method)
        self.assertIn("Amendment materiality and candidate lifecycle", method)
        self.assertIn("Review boundary and evidence identity", method)
        self.assertIn("Gate multiplication", method)
        self.assertIn("ordinary local commit", method)
        self.assertIn("## Delivery postures and the alpha-light projection", method)
        self.assertIn("## Parallel delivery and convergence", method)

    def test_alpha_light_is_an_l2_projection_with_consequence_overrides(self) -> None:
        method = (ROOT / "DEVELOPMENT_METHODOLOGY.md").read_text(encoding="utf-8")
        template = (ROOT / "templates/alpha-light-feature-brief.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("### Alpha-light L2", method)
        self.assertIn("Package acceptance", method)
        self.assertIn("Integrated alpha checkpoint", method)
        self.assertIn("It is not an `L0`", template)
        self.assertIn("does not override an `L3` consequence trigger", template)
        self.assertIn("sensitive or live data", method.lower())

    def test_parallel_lanes_converge_under_one_parent_authority(self) -> None:
        method = (ROOT / "DEVELOPMENT_METHODOLOGY.md").read_text(encoding="utf-8")
        interfaces = (ROOT / "docs/INTEGRATION_INTERFACES.md").read_text(
            encoding="utf-8"
        )
        for phrase in (
            "pinned input or base revision",
            "non-overlapping mutable paths",
            "One named integrator",
            "integrated candidate",
            "Lane completion is evidence",
        ):
            self.assertIn(phrase, method)
        self.assertIn('"schema": "saed.execution-result/2"', interfaces)
        self.assertIn('"permission": "isolated-write"', interfaces)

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
        self.assertIn("docs/assets/saed-overview.svg", manifest["files"])
        self.assertIn(
            "docs/decisions/0003-separate-tagged-and-mainline-inventories.md",
            manifest["files"],
        )
        self.assertIn("release/mainline-allowlist.json", manifest["files"])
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
        self.assertEqual("1.3", manifest["release"]["method_version"])
        self.assertEqual("1.3.0", manifest["release"]["source_version"])
        self.assertEqual("v1.3.0", manifest["release"]["tag"])
        self.assertEqual("released", manifest["release"]["status"])
        self.assertEqual("saed-standalone", manifest["release"]["profile_id"])

    def test_historical_release_and_mainline_candidate_are_distinct(self) -> None:
        manifest = json.loads(
            (ROOT / "release/publication-manifest.json").read_text(encoding="utf-8")
        )
        allowlist = json.loads(
            (ROOT / "release/mainline-allowlist.json").read_text(encoding="utf-8")
        )
        method = (ROOT / "DEVELOPMENT_METHODOLOGY.md").read_text(encoding="utf-8")
        self.assertEqual("1.3", manifest["release"]["method_version"])
        self.assertEqual("v1.3.0", allowlist["base_release"]["tag"])
        self.assertEqual("unreleased", allowlist["status"])
        self.assertIn("**Version:** 1.4", method)
        self.assertIn("**Status:** Unreleased working candidate", method)

    def test_release_source_is_closed_not_a_candidate(self) -> None:
        status = (ROOT / "docs/STATUS.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        checklist = (ROOT / "release/RELEASE_CHECKLIST.md").read_text(
            encoding="utf-8"
        )
        for text in (status, readme):
            self.assertIn("v1.3.0", text)
            self.assertNotIn("release candidate", text.lower())
        self.assertNotIn("- [ ]", checklist)


if __name__ == "__main__":
    unittest.main()
