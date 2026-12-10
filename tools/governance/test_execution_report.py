#!/usr/bin/env python3
"""Standard-library tests for the governance execution reporting utility.

Uses synthetic data and temporary disposable Git repositories. Does not
touch real accounting files or the live repository.
"""

import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

# Add the tools/governance directory to the path so we can import the utility
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "governance"))

from execution_report import (
    sha256_bytes,
    collect_repository_state,
    collect_charter_identity,
    collect_changed_files,
    load_findings_register,
    generate_markdown_report,
    generate_json_evidence,
    run_validation_mode,
    git,
)


class TestSha256Bytes(unittest.TestCase):
    """Test SHA-256 byte hashing."""

    def test_known_vector(self):
        data = b"hello world"
        expected = "b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9"
        self.assertEqual(sha256_bytes(data), expected)

    def test_empty_bytes(self):
        data = b""
        expected = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
        self.assertEqual(sha256_bytes(data), expected)


class TestSyntheticGitRepo(unittest.TestCase):
    """Tests using a temporary disposable Git repository."""

    def setUp(self):
        self.tmpdir = tempfile.mkdtemp(prefix="rt_gov_test_")
        self.repo = Path(self.tmpdir) / "repo"
        self.repo.mkdir()
        # Initialize git repo
        subprocess.run(
            ["git", "init"],
            cwd=self.repo,
            capture_output=True,
            check=True,
        )
        subprocess.run(
            ["git", "config", "user.email", "test@test.test"],
            cwd=self.repo,
            capture_output=True,
            check=True,
        )
        subprocess.run(
            ["git", "config", "user.name", "Test"],
            cwd=self.repo,
            capture_output=True,
            check=True,
        )
        # Create an initial commit
        (self.repo / "README.md").write_text("# Test Repo\n", encoding="utf-8")
        subprocess.run(
            ["git", "add", "README.md"],
            cwd=self.repo,
            capture_output=True,
            check=True,
        )
        subprocess.run(
            ["git", "commit", "-m", "Initial commit"],
            cwd=self.repo,
            capture_output=True,
            check=True,
        )
        self.initial_commit = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=self.repo,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()

    def test_collect_repository_state(self):
        state = collect_repository_state(self.repo)
        self.assertEqual(Path(state["repository_root"]).resolve(), self.repo.resolve())
        self.assertEqual(state["HEAD"], self.initial_commit)
        # HEAD_parent may be None for initial commit; that's expected
        if state["HEAD_parent"] is not None:
            self.assertNotEqual(state["HEAD_parent"], state["HEAD"])
        self.assertEqual(state["status_porcelain"], "")

    def test_collect_charter_identity(self):
        # Create a charter file
        charter_content = b"# RapidTally-Ace Project Charter\nVersion 1.0\n"
        (self.repo / "PROJECT_CHARTER.md").write_bytes(charter_content)
        subprocess.run(
            ["git", "add", "PROJECT_CHARTER.md"],
            cwd=self.repo,
            capture_output=True,
            check=True,
        )
        subprocess.run(
            ["git", "commit", "-m", "Add charter"],
            cwd=self.repo,
            capture_output=True,
            check=True,
        )

        identity = collect_charter_identity(self.repo, "PROJECT_CHARTER.md")
        self.assertIsNotNone(identity.get("committed_blob_id"))
        # The utility correctly reports whether working copy matches committed blob.
        # On Windows with autocrlf, they may differ; the utility detects this.
        self.assertIsInstance(identity["working_copy_byte_identical"], bool)
        self.assertIsInstance(identity["working_copy_sha256"], str)
        self.assertEqual(len(identity["working_copy_sha256"]), 64)
        self.assertEqual(len(identity["committed_blob_sha256"]), 64)

    def test_collect_changed_files(self):
        # Make a second commit with changes
        (self.repo / "file1.txt").write_text("line1\nline2\n", encoding="utf-8")
        subprocess.run(
            ["git", "add", "file1.txt"],
            cwd=self.repo,
            capture_output=True,
            check=True,
        )
        subprocess.run(
            ["git", "commit", "-m", "Add file1"],
            cwd=self.repo,
            capture_output=True,
            check=True,
        )

        changed = collect_changed_files(self.repo, self.initial_commit)
        self.assertEqual(changed["baseline_commit"], self.initial_commit)
        self.assertGreater(changed["insertions"], 0)
        self.assertGreater(changed["changed_file_count"], 0)
        found_file1 = any(cf["path"] == "file1.txt" for cf in changed["changed_files"])
        self.assertTrue(found_file1, "file1.txt should be in changed files")

    def test_collect_changed_files_no_baseline(self):
        changed = collect_changed_files(self.repo, None)
        self.assertIsNone(changed["baseline_commit"])
        self.assertEqual(changed["insertions"], 0)
        self.assertEqual(changed["deletions"], 0)


class TestFindingsRegisterValidation(unittest.TestCase):
    """Test findings register loading and validation."""

    def setUp(self):
        self.tmpdir = tempfile.mkdtemp(prefix="rt_findings_test_")

    def test_valid_register(self):
        register = {
            "schema": "rapidtally-findings-register-v1",
            "total_findings": 3,
            "findings": [
                {
                    "id": "F-001",
                    "original_severity": "HIGH",
                    "description": "Test finding 1",
                    "remediation_evidence": "Committed change at HEAD",
                    "verification_evidence": "Git blob abc123",
                    "primary_status": "CLOSED_INDEPENDENTLY_VERIFIED",
                    "remaining_limitation": "None",
                },
                {
                    "id": "F-002",
                    "original_severity": "MEDIUM",
                    "description": "Test finding 2",
                    "remediation_evidence": "None",
                    "verification_evidence": "None",
                    "primary_status": "INSUFFICIENT_EVIDENCE",
                    "remaining_limitation": "No records found",
                },
                {
                    "id": "F-003",
                    "original_severity": "LOW",
                    "description": "Test finding 3",
                    "remediation_evidence": "Partial fix applied",
                    "verification_evidence": "Pending review",
                    "primary_status": "REMEDIATED_VERIFICATION_PENDING",
                    "remaining_limitation": "Verification pending",
                },
            ],
        }
        reg_path = Path(self.tmpdir) / "register.json"
        reg_path.write_text(json.dumps(register), encoding="utf-8")

        result = load_findings_register(reg_path)
        v = result["validation"]
        self.assertTrue(v["valid"])
        self.assertEqual(v["total_findings"], 3)
        self.assertEqual(v["unique_ids"], 3)
        self.assertEqual(v["duplicate_ids"], [])
        self.assertEqual(v["missing_ids"], [])
        self.assertEqual(v["unknown_statuses"], [])
        self.assertEqual(v["status_counts"]["CLOSED_INDEPENDENTLY_VERIFIED"], 1)
        self.assertEqual(v["status_counts"]["INSUFFICIENT_EVIDENCE"], 1)
        self.assertEqual(v["status_counts"]["REMEDIATED_VERIFICATION_PENDING"], 1)

    def test_duplicate_ids(self):
        register = {
            "schema": "rapidtally-findings-register-v1",
            "total_findings": 2,
            "findings": [
                {
                    "id": "F-001",
                    "original_severity": "HIGH",
                    "description": "Test",
                    "remediation_evidence": "None",
                    "verification_evidence": "None",
                    "primary_status": "OPEN",
                    "remaining_limitation": "None",
                },
                {
                    "id": "F-001",
                    "original_severity": "HIGH",
                    "description": "Duplicate",
                    "remediation_evidence": "None",
                    "verification_evidence": "None",
                    "primary_status": "OPEN",
                    "remaining_limitation": "None",
                },
            ],
        }
        reg_path = Path(self.tmpdir) / "register_dup.json"
        reg_path.write_text(json.dumps(register), encoding="utf-8")

        result = load_findings_register(reg_path)
        v = result["validation"]
        self.assertFalse(v["valid"])
        self.assertIn("F-001", v["duplicate_ids"])

    def test_missing_ids(self):
        register = {
            "schema": "rapidtally-findings-register-v1",
            "total_findings": 3,
            "findings": [
                {
                    "id": "F-001",
                    "original_severity": "HIGH",
                    "description": "Test",
                    "remediation_evidence": "None",
                    "verification_evidence": "None",
                    "primary_status": "OPEN",
                    "remaining_limitation": "None",
                },
                {
                    "id": "F-003",
                    "original_severity": "HIGH",
                    "description": "Test",
                    "remediation_evidence": "None",
                    "verification_evidence": "None",
                    "primary_status": "OPEN",
                    "remaining_limitation": "None",
                },
            ],
        }
        reg_path = Path(self.tmpdir) / "register_missing.json"
        reg_path.write_text(json.dumps(register), encoding="utf-8")

        result = load_findings_register(reg_path)
        v = result["validation"]
        self.assertFalse(v["valid"])
        self.assertIn("F-002", v["missing_ids"])

    def test_unknown_status(self):
        register = {
            "schema": "rapidtally-findings-register-v1",
            "total_findings": 1,
            "findings": [
                {
                    "id": "F-001",
                    "original_severity": "HIGH",
                    "description": "Test",
                    "remediation_evidence": "None",
                    "verification_evidence": "None",
                    "primary_status": "NOT_A_REAL_STATUS",
                    "remaining_limitation": "None",
                },
            ],
        }
        reg_path = Path(self.tmpdir) / "register_bad_status.json"
        reg_path.write_text(json.dumps(register), encoding="utf-8")

        result = load_findings_register(reg_path)
        v = result["validation"]
        self.assertFalse(v["valid"])
        self.assertIn("F-001", v["unknown_statuses"])

    def test_closure_without_evidence(self):
        register = {
            "schema": "rapidtally-findings-register-v1",
            "total_findings": 1,
            "findings": [
                {
                    "id": "F-001",
                    "original_severity": "HIGH",
                    "description": "Test",
                    "remediation_evidence": "None",
                    "verification_evidence": "None",
                    "primary_status": "CLOSED_INDEPENDENTLY_VERIFIED",
                    "remaining_limitation": "None",
                },
            ],
        }
        reg_path = Path(self.tmpdir) / "register_no_evidence.json"
        reg_path.write_text(json.dumps(register), encoding="utf-8")

        result = load_findings_register(reg_path)
        v = result["validation"]
        self.assertFalse(v["valid"])
        self.assertIn("F-001", v["findings_without_evidence"])

    def test_nine_of_twenty_six_detection(self):
        """Negative test: a register with only 9 of 26 required IDs must fail validation."""
        findings = []
        for i in range(1, 10):  # F-001 through F-009 only
            findings.append({
                "id": f"F-{i:03d}",
                "original_severity": "HIGH",
                "description": f"Finding F-{i:03d}",
                "remediation_evidence": "None",
                "verification_evidence": "None",
                "primary_status": "INSUFFICIENT_EVIDENCE",
                "remaining_limitation": "No records",
            })
        register = {
            "schema": "rapidtally-findings-register-v1",
            "total_findings": 26,
            "findings": findings,
        }
        reg_path = Path(self.tmpdir) / "register_partial.json"
        reg_path.write_text(json.dumps(register), encoding="utf-8")

        result = load_findings_register(reg_path)
        v = result["validation"]
        self.assertFalse(v["valid"])
        # Should report missing IDs F-010 through F-026
        self.assertGreater(len(v["missing_ids"]), 0)
        self.assertTrue(any("F-026" in mid for mid in v["missing_ids"]))


class TestRunValidationMode(unittest.TestCase):
    """Test the validation mode of the reporting utility."""

    def setUp(self):
        self.tmpdir = tempfile.mkdtemp(prefix="rt_validation_test_")

    def test_all_pass(self):
        fv = {
            "validation": {
                "valid": True,
                "duplicate_ids": [],
                "missing_ids": [],
                "unknown_statuses": [],
                "findings_without_evidence": [],
                "status_counts": {
                    "CLOSED_INDEPENDENTLY_VERIFIED": 2,
                    "INSUFFICIENT_EVIDENCE": 1,
                },
                "total_findings": 3,
                "all_single_status": True,
            }
        }
        result = run_validation_mode(fv)
        self.assertTrue(result["all_checks_passed"])
        self.assertEqual(len(result["checks"]), 9)

    def test_duplicate_ids_fail(self):
        fv = {
            "validation": {
                "valid": False,
                "duplicate_ids": ["F-001"],
                "missing_ids": [],
                "unknown_statuses": [],
                "findings_without_evidence": [],
                "status_counts": {},
                "total_findings": 0,
                "all_single_status": True,
            }
        }
        result = run_validation_mode(fv)
        self.assertFalse(result["all_checks_passed"])
        failed = [c for c in result["checks"] if not c["passed"]]
        # Duplicate IDs trigger both no_duplicate_ids and no_contradictory_completion
        # (invalid findings state means completion claim is contradictory)
        self.assertEqual(len(failed), 2)
        check_names = [c["check"] for c in failed]
        self.assertIn("no_duplicate_ids", check_names)
        self.assertIn("no_contradictory_completion", check_names)

    def test_missing_f029_from_32_register(self):
        """Negative test: a 32-finding register missing F-029 must fail validation."""
        findings = []
        for i in range(1, 33):
            if i == 29:
                continue  # Skip F-029
            findings.append({
                "id": "F-%03d" % i,
                "original_severity": "HIGH",
                "description": "Finding F-%03d" % i,
                "remediation_evidence": "None",
                "verification_evidence": "None",
                "primary_status": "INSUFFICIENT_EVIDENCE",
                "remaining_limitation": "No records",
            })
        register = {
            "schema": "rapidtally-findings-register-v1",
            "total_findings": 32,
            "findings": findings,
        }
        reg_path = Path(self.tmpdir) / "register_no_f029.json"
        reg_path.write_text(json.dumps(register), encoding="utf-8")

        result = load_findings_register(reg_path)
        v = result["validation"]
        self.assertFalse(v["valid"])
        self.assertIn("F-029", v["missing_ids"])

    def test_incorrect_status_totals(self):
        """Negative test: status counts that don't sum to total_findings must fail."""
        fv = {
            "validation": {
                "valid": True,
                "duplicate_ids": [],
                "missing_ids": [],
                "unknown_statuses": [],
                "findings_without_evidence": [],
                "status_counts": {
                    "CLOSED_INDEPENDENTLY_VERIFIED": 5,
                    "INSUFFICIENT_EVIDENCE": 20,
                },
                "total_findings": 32,
                "all_single_status": True,
            }
        }
        result = run_validation_mode(fv)
        self.assertFalse(result["all_checks_passed"])
        failed = [c for c in result["checks"] if not c["passed"]]
        self.assertTrue(any(c["check"] == "totals_reconcile" for c in failed))

    def test_stale_head_identifier(self):
        """Negative test: a report with a stale HEAD identifier must fail validation."""
        fv = {
            "validation": {
                "valid": True,
                "duplicate_ids": [],
                "missing_ids": [],
                "unknown_statuses": [],
                "findings_without_evidence": [],
                "status_counts": {
                    "CLOSED_INDEPENDENTLY_VERIFIED": 6,
                    "INSUFFICIENT_EVIDENCE": 26,
                },
                "total_findings": 32,
                "all_single_status": True,
            }
        }
        repo_state = {"HEAD": "actual_head_123"}
        charter_identity = {"committed_blob_sha256": "a" * 64}
        result = run_validation_mode(
            fv,
            expected_head="stale_head_456",
            expected_charter_sha256="a" * 64,
            repo_state=repo_state,
            charter_identity=charter_identity,
        )
        self.assertFalse(result["all_checks_passed"])
        failed = [c for c in result["checks"] if not c["passed"]]
        self.assertTrue(any(c["check"] == "head_not_stale" for c in failed))

    def test_incorrect_charter_sha256(self):
        """Negative test: an incorrect committed charter SHA-256 must fail validation."""
        fv = {
            "validation": {
                "valid": True,
                "duplicate_ids": [],
                "missing_ids": [],
                "unknown_statuses": [],
                "findings_without_evidence": [],
                "status_counts": {
                    "CLOSED_INDEPENDENTLY_VERIFIED": 6,
                    "INSUFFICIENT_EVIDENCE": 26,
                },
                "total_findings": 32,
                "all_single_status": True,
            }
        }
        repo_state = {"HEAD": "abc123"}
        charter_identity = {"committed_blob_sha256": "b" * 64}
        result = run_validation_mode(
            fv,
            expected_head="abc123",
            expected_charter_sha256="a" * 64,
            repo_state=repo_state,
            charter_identity=charter_identity,
        )
        self.assertFalse(result["all_checks_passed"])
        failed = [c for c in result["checks"] if not c["passed"]]
        self.assertTrue(any(c["check"] == "charter_sha256_correct" for c in failed))

    def test_contradictory_execution_completion(self):
        """Negative test: contradictory completion state (valid findings but stale HEAD) must fail."""
        fv = {
            "validation": {
                "valid": True,
                "duplicate_ids": [],
                "missing_ids": [],
                "unknown_statuses": [],
                "findings_without_evidence": [],
                "status_counts": {
                    "CLOSED_INDEPENDENTLY_VERIFIED": 6,
                    "INSUFFICIENT_EVIDENCE": 26,
                },
                "total_findings": 32,
                "all_single_status": True,
            }
        }
        repo_state = {"HEAD": "actual_head_123"}
        charter_identity = {"committed_blob_sha256": "a" * 64}
        result = run_validation_mode(
            fv,
            expected_head="stale_head_456",
            expected_charter_sha256=None,
            repo_state=repo_state,
            charter_identity=charter_identity,
        )
        self.assertFalse(result["all_checks_passed"])
        failed = [c for c in result["checks"] if not c["passed"]]
        self.assertTrue(any(c["check"] == "no_contradictory_completion" for c in failed))

    def test_valid_execution_state(self):
        """Positive test: a consistent execution state passes all validation checks."""
        fv = {
            "validation": {
                "valid": True,
                "duplicate_ids": [],
                "missing_ids": [],
                "unknown_statuses": [],
                "findings_without_evidence": [],
                "status_counts": {
                    "CLOSED_INDEPENDENTLY_VERIFIED": 6,
                    "INSUFFICIENT_EVIDENCE": 26,
                },
                "total_findings": 32,
                "all_single_status": True,
            }
        }
        repo_state = {"HEAD": "abc123"}
        charter_identity = {"committed_blob_sha256": "a" * 64}
        result = run_validation_mode(
            fv,
            expected_head="abc123",
            expected_charter_sha256="a" * 64,
            repo_state=repo_state,
            charter_identity=charter_identity,
        )
        self.assertTrue(result["all_checks_passed"])
        self.assertEqual(len(result["checks"]), 9)

    def test_incomplete_execution_state_rejected(self):
        """Negative test: an execution state with missing findings is rejected."""
        fv = {
            "validation": {
                "valid": False,
                "duplicate_ids": [],
                "missing_ids": ["F-029"],
                "unknown_statuses": [],
                "findings_without_evidence": [],
                "status_counts": {
                    "INSUFFICIENT_EVIDENCE": 20,
                },
                "total_findings": 32,
                "all_single_status": True,
            }
        }
        repo_state = {"HEAD": "abc123"}
        charter_identity = {"committed_blob_sha256": "a" * 64}
        result = run_validation_mode(
            fv,
            expected_head="abc123",
            expected_charter_sha256="a" * 64,
            repo_state=repo_state,
            charter_identity=charter_identity,
        )
        self.assertFalse(result["all_checks_passed"])
        failed = [c for c in result["checks"] if not c["passed"]]
        self.assertTrue(any(c["check"] == "no_missing_ids" for c in failed))
        self.assertTrue(any(c["check"] == "no_contradictory_completion" for c in failed))


class TestReportGeneration(unittest.TestCase):
    """Test markdown and JSON report generation."""

    def test_markdown_report_structure(self):
        repo_state = {
            "repository_root": "/tmp/test",
            "branch": "docs/project-charter-governance",
            "HEAD": "abc123",
            "HEAD_parent": "def456",
            "object_format": "sha1",
            "status_porcelain": "",
        }
        charter_identity = {
            "committed_blob_id": "blob123",
            "committed_blob_sha256": "a" * 64,
            "committed_blob_byte_count": 1000,
            "committed_blob_line_count": 50,
            "working_copy_sha256": "a" * 64,
            "working_copy_byte_count": 1000,
            "working_copy_line_count": 50,
            "working_copy_byte_identical": True,
        }
        changed_files = {
            "baseline_commit": "def456",
            "changed_file_count": 2,
            "insertions": 10,
            "deletions": 5,
            "changed_files": [
                {"path": "file1.md", "insertions": 5, "deletions": 2},
                {"path": "file2.md", "insertions": 5, "deletions": 3},
            ],
        }
        findings_validation = {
            "validation": {
                "valid": True,
                "total_findings": 32,
                "unique_ids": 32,
                "duplicate_ids": [],
                "missing_ids": [],
                "unknown_statuses": [],
                "findings_without_evidence": [],
                "status_counts": {
                    "CLOSED_INDEPENDENTLY_VERIFIED": 6,
                    "INSUFFICIENT_EVIDENCE": 26,
                },
                "errors": [],
            }
        }

        report = generate_markdown_report(
            repo_state, charter_identity, changed_files, findings_validation
        )
        self.assertIn("# Execution Report", report)
        self.assertIn("abc123", report)
        self.assertIn("blob123", report)
        self.assertIn("a" * 64, report)
        self.assertNotIn("FINDINGS_REGISTER_MARKER", report)

    def test_json_evidence_structure(self):
        repo_state = {"HEAD": "abc123"}
        charter_identity = {"committed_blob_sha256": "a" * 64}
        changed_files = {"insertions": 0, "deletions": 0}
        findings_validation = None

        evidence = generate_json_evidence(repo_state, charter_identity, changed_files, findings_validation)
        self.assertEqual(evidence["repository_state"]["HEAD"], "abc123")
        self.assertEqual(evidence["charter_identity"]["committed_blob_sha256"], "a" * 64)
        self.assertIsNone(evidence["findings_validation"])


if __name__ == "__main__":
    unittest.main()
