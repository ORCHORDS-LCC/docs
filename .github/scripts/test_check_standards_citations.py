#!/usr/bin/env python3
"""Unit tests for check_standards_citations.py."""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("gate", HERE / "check_standards_citations.py")
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)


class GateTests(unittest.TestCase):
    def setUp(self):
        self.registry = gate.load_registry()

    def _run(self, text, strict=False):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "card.md"
            p.write_text(text, encoding="utf-8")
            return gate.check([p], self.registry, strict=strict)

    def test_published_citations_pass(self):
        errors, _, _ = self._run("See ISO/IEC 27001:2022 and NIST SP 800-53 Rev. 5.")
        self.assertEqual(errors, [])

    def test_invalid_designator_fails(self):
        errors, _, _ = self._run("See ISO/IEC 62443 for industrial control systems.")
        self.assertEqual([e[1] for e in errors], ["ISO/IEC 62443"])

    def test_invalid_edition_fails(self):
        errors, _, _ = self._run("See ISO/IEC 27031:2023.")
        self.assertEqual([e[1] for e in errors], ["ISO/IEC 27031:2023"])

    def test_unknown_is_warning_unless_strict(self):
        err, _, unknown = self._run("See ISO 99999:2020.")
        self.assertEqual(err, [])
        self.assertIn("ISO 99999:2020", unknown)
        err, _, _ = self._run("See ISO 99999:2020.", strict=True)
        self.assertTrue(err)

    def test_joint_designations_are_matched(self):
        errors, _, unknown = self._run("See ISO/IEC/IEEE 12207:2026 and ISO/TS 22317:2021.")
        self.assertEqual(errors, [])
        self.assertEqual(unknown, {})
        errors, _, _ = self._run("See ISO/IEC/IEEE 12207:2024.")
        self.assertEqual([e[1] for e in errors], ["ISO/IEC/IEEE 12207:2024"])

    def test_nist_long_and_suffixed_designators_are_matched(self):
        errors, _, unknown = self._run("See NIST IR 8259A and NIST SP 800-63B-4.")
        self.assertEqual(errors, [])
        self.assertEqual(unknown, {})
        errors, _, _ = self._run("See NIST FIPS 180-5 and NIST SP 800-37 Rev. 3.")
        self.assertEqual(sorted(e[1] for e in errors), ["NIST FIPS 180-5", "NIST SP 800-37 Rev. 3"])
        errors, _, unknown = self._run("See NIST SP 800-161r1 and NIST SP 800-53r5.")
        self.assertEqual(errors, [])
        self.assertEqual(unknown, {})

    def test_series_labels_are_accepted_without_warning(self):
        errors, warnings, unknown = self._run("See the NIST SP 800 series and the ISO 14000 family.")
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])
        self.assertEqual(unknown, {})

    def test_draft_only_identifiers_warn(self):
        errors, warnings, _ = self._run("NIST SP 800-155 is an Initial Public Draft.")
        self.assertEqual(errors, [])
        self.assertEqual([w[1] for w in warnings], ["NIST SP 800-155"])

    def test_exemptions_skip_known_corrective_mentions(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "card.md"
            p.write_text("There is no ISO/IEC 27035-3:2023.", encoding="utf-8")
            rel = (p.resolve()).as_posix()
            errors, _, _ = self._run("There is no ISO/IEC 27035-3:2023.")
            self.assertTrue(errors)
            errors, _, _ = gate.check([p], self.registry, exemptions={(rel, "ISO/IEC 27035-3:2023")})
            self.assertEqual(errors, [])

    def test_changelog_is_skipped(self):
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / "CHANGELOG.md").write_text("ISO/IEC 9001 was wrong.", encoding="utf-8")
            (Path(td) / "card.md").write_text("See ISO/IEC 27001:2022.", encoding="utf-8")
            names = [p.name for p in gate.iter_markdown(Path(td))]
            self.assertEqual(names, ["card.md"])

    def test_exemptions_file_is_loadable(self):
        exemptions = gate.load_exemptions()
        self.assertIn(
            ("docs/knowledge/security/ISO_IEC_27035_3_2023_INCIDENT_RESPONSE_EXERCISES_GOVERNANCE.md",
             "ISO/IEC 27035-3:2023"),
            exemptions,
        )

    def test_registry_has_no_invalid_self_references(self):
        self.assertIn("ISO 19011:2018", self.registry)
        self.assertEqual(self.registry["ISO 19011:2018"], "published")
        self.assertEqual(self.registry["ISO/IEC 62443"], "invalid_designator")


if __name__ == "__main__":
    unittest.main(verbosity=2)
