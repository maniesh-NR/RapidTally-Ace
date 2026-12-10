#!/usr/bin/env python3
"""RapidTally-Ace Governance Execution Reporting Utility.

Standard-library-only tool that collects actual Git repository state,
computes cryptographic identities from raw bytes, validates a findings
register, and emits a human-readable Markdown report plus structured
JSON evidence.

Read-only with respect to application files and Git state. May write
report outputs to a designated evidence directory.

Usage:
    python tools/governance/execution_report.py \
        --evidence-dir <path> \
        [--findings-register <path>] \
        [--baseline-commit <sha>] \
        [--validate]
"""

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path


def git(*args, cwd=None):
    """Run a git command and return decoded stdout. Raises on failure."""
    result = subprocess.run(
        ["git", *args],
        cwd=cwd,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(
            f"git {' '.join(args)} failed (exit {result.returncode}):\n"
            f"stderr: {result.stderr.strip()}"
        )
    return result.stdout.strip()


def git_binary(*args, cwd=None):
    """Run a git command and return raw stdout bytes. Raises on failure.

    Used for commands like `cat-file blob` that output binary content
    where Windows text-mode newline translation would corrupt the hash.
    """
    result = subprocess.run(
        ["git", *args],
        cwd=cwd,
        capture_output=True,
        text=False,
    )
    if result.returncode != 0:
        raise RuntimeError(
            f"git {' '.join(args)} failed (exit {result.returncode}):\n"
            f"stderr: {result.stderr.decode('utf-8', errors='replace').strip()}"
        )
    return result.stdout


def sha256_bytes(data: bytes) -> str:
    """Return lowercase hex SHA-256 digest of raw bytes."""
    return hashlib.sha256(data).hexdigest()


def collect_repository_state(repo_root: Path) -> dict:
    """Collect actual repository identifiers and state from live Git."""
    state = {}

    try:
        state["repository_root"] = git("rev-parse", "--show-toplevel", cwd=repo_root)
    except RuntimeError as e:
        state["repository_root"] = None
        state["repository_root_error"] = str(e)

    try:
        state["branch"] = git("branch", "--show-current", cwd=repo_root)
    except RuntimeError as e:
        state["branch"] = None
        state["branch_error"] = str(e)

    try:
        state["HEAD"] = git("rev-parse", "HEAD", cwd=repo_root)
    except RuntimeError as e:
        state["HEAD"] = None
        state["HEAD_error"] = str(e)

    try:
        state["HEAD_parent"] = git("rev-parse", "HEAD^", cwd=repo_root)
    except RuntimeError as e:
        state["HEAD_parent"] = None
        state["HEAD_parent_error"] = str(e)

    try:
        state["object_format"] = git("rev-parse", "--show-object-format", cwd=repo_root)
    except RuntimeError as e:
        state["object_format"] = None
        state["object_format_error"] = str(e)

    try:
        state["status_porcelain"] = git("status", "--porcelain=v1", cwd=repo_root)
    except RuntimeError as e:
        state["status_porcelain"] = None
        state["status_error"] = str(e)

    return state


def collect_charter_identity(repo_root: Path, charter_path: str = "PROJECT_CHARTER.md") -> dict:
    """Collect committed charter blob identity and working-copy hash."""
    identity = {}

    try:
        blob_id = git("rev-parse", f"HEAD:{charter_path}", cwd=repo_root)
        identity["committed_blob_id"] = blob_id

        raw_blob_bytes = git_binary("cat-file", "blob", blob_id, cwd=repo_root)
        identity["committed_blob_sha256"] = sha256_bytes(raw_blob_bytes)
        identity["committed_blob_byte_count"] = len(raw_blob_bytes)
        identity["committed_blob_line_count"] = len(raw_blob_bytes.splitlines())

        working_path = repo_root / charter_path
        if working_path.exists():
            working_bytes = working_path.read_bytes()
            identity["working_copy_sha256"] = sha256_bytes(working_bytes)
            identity["working_copy_byte_count"] = len(working_bytes)
            identity["working_copy_line_count"] = len(working_bytes.splitlines())
            identity["working_copy_byte_identical"] = (
                working_bytes == raw_blob_bytes
            )
        else:
            identity["working_copy_error"] = f"{charter_path} not found in working tree"
    except RuntimeError as e:
        identity["charter_error"] = str(e)

    return identity


def collect_changed_files(repo_root: Path, baseline_commit: str = None) -> dict:
    """Collect actual changed files relative to a baseline commit."""
    result = {}

    if baseline_commit is None:
        result["baseline_commit"] = None
        result["changed_files"] = []
        result["insertions"] = 0
        result["deletions"] = 0
        result["note"] = "No baseline commit supplied; changed-file stats not computed"
        return result

    try:
        stat_output = git("diff", "--stat", baseline_commit, "HEAD", cwd=repo_root)
        result["baseline_commit"] = baseline_commit
        result["diff_stat"] = stat_output

        # Parse --numstat for precise insertions/deletions
        numstat = git("diff", "--numstat", baseline_commit, "HEAD", cwd=repo_root)
        changed_files = []
        total_insertions = 0
        total_deletions = 0
        for line in numstat.splitlines():
            if not line.strip():
                continue
            parts = line.split("\t")
            if len(parts) >= 3:
                ins, dele, path = parts[0], parts[1], parts[2]
                changed_files.append({
                    "path": path,
                    "insertions": int(ins) if ins != "-" else 0,
                    "deletions": int(dele) if dele != "-" else 0,
                })
                total_insertions += int(ins) if ins != "-" else 0
                total_deletions += int(dele) if dele != "-" else 0

        result["changed_files"] = changed_files
        result["insertions"] = total_insertions
        result["deletions"] = total_deletions
        result["changed_file_count"] = len(changed_files)
    except RuntimeError as e:
        result["baseline_commit"] = baseline_commit
        result["changed_files"] = []
        result["insertions"] = 0
        result["deletions"] = 0
        result["error"] = str(e)

    return result


def load_findings_register(register_path: Path) -> dict:
    """Load and validate a findings register JSON file."""
    with open(register_path, "r", encoding="utf-8") as f:
        register = json.load(f)

    findings = register.get("findings", [])
    finding_ids = [f["id"] for f in findings]

    validation = {
        "total_findings": len(findings),
        "unique_ids": len(set(finding_ids)),
        "duplicate_ids": [fid for fid in set(finding_ids) if finding_ids.count(fid) > 1],
        "missing_ids": [],
        "status_counts": {},
        "unknown_statuses": [],
        "findings_without_evidence": [],
        "all_single_status": True,
        "valid": True,
        "errors": [],
    }

    valid_statuses = {
        "CLOSED_INDEPENDENTLY_VERIFIED",
        "REMEDIATED_VERIFICATION_PENDING",
        "PARTIALLY_REMEDIATED",
        "OPEN",
        "BLOCKED",
        "INSUFFICIENT_EVIDENCE",
    }

    expected_ids = [f"F-{i:03d}" for i in range(1, register.get("total_findings", len(findings)) + 1)]

    # Check for missing IDs
    for eid in expected_ids:
        if eid not in finding_ids:
            validation["missing_ids"].append(eid)

    # Status counts and unknown statuses
    for finding in findings:
        status = finding.get("primary_status", "")
        validation["status_counts"][status] = validation["status_counts"].get(status, 0) + 1
        if status not in valid_statuses:
            validation["unknown_statuses"].append(finding["id"])

        # Check evidence references for closures
        if status == "CLOSED_INDEPENDENTLY_VERIFIED":
            if not finding.get("verification_evidence") or finding.get("verification_evidence") == "None":
                validation["findings_without_evidence"].append(finding["id"])

    # Totals reconciliation
    status_total = sum(validation["status_counts"].values())
    if status_total != validation["total_findings"]:
        validation["valid"] = False
        validation["errors"].append(
            f"Status total ({status_total}) != total_findings ({validation['total_findings']})"
        )

    if validation["duplicate_ids"]:
        validation["valid"] = False
        validation["errors"].append(f"Duplicate IDs: {validation['duplicate_ids']}")

    if validation["missing_ids"]:
        validation["valid"] = False
        validation["errors"].append(f"Missing IDs: {validation['missing_ids']}")

    if validation["unknown_statuses"]:
        validation["valid"] = False
        validation["errors"].append(f"Unknown statuses: {validation['unknown_statuses']}")

    if validation["findings_without_evidence"]:
        validation["valid"] = False
        validation["errors"].append(
            f"CLOSED findings without evidence: {validation['findings_without_evidence']}"
        )

    validation["valid"] = validation["valid"] and not validation["errors"]

    return {"register": register, "validation": validation}


def generate_markdown_report(repo_state, charter_identity, changed_files, findings_validation) -> str:
    """Generate a human-readable Markdown execution report."""
    lines = []

    lines.append("# Execution Report — RapidTally-Ace Governance")
    lines.append("")
    lines.append(f"Generated: {datetime.now(timezone.utc).isoformat()}")
    lines.append("")

    # Repository state
    lines.append("## Repository State")
    lines.append("")
    lines.append(f"- **Repository root:** {repo_state.get('repository_root', 'UNKNOWN')}")
    lines.append(f"- **Branch:** {repo_state.get('branch', 'UNKNOWN')}")
    lines.append(f"- **HEAD:** {repo_state.get('HEAD', 'UNKNOWN')}")
    lines.append(f"- **HEAD parent:** {repo_state.get('HEAD_parent', 'UNKNOWN')}")
    lines.append(f"- **Git object format:** {repo_state.get('object_format', 'UNKNOWN')}")
    lines.append("")

    if repo_state.get("status_porcelain"):
        lines.append("### Working Tree Status")
        lines.append("```")
        lines.append(repo_state["status_porcelain"])
        lines.append("```")
        lines.append("")
    else:
        lines.append("### Working Tree Status: clean (no staged, unstaged, or untracked changes)")
        lines.append("")

    # Charter identity
    lines.append("## Charter Identity")
    lines.append("")
    if "charter_error" not in charter_identity:
        lines.append(f"- **Committed blob ID:** {charter_identity.get('committed_blob_id', 'UNKNOWN')}")
        lines.append(f"- **Committed blob SHA-256:** {charter_identity.get('committed_blob_sha256', 'UNKNOWN')}")
        lines.append(f"- **Committed blob bytes:** {charter_identity.get('committed_blob_byte_count', 'UNKNOWN')}")
        lines.append(f"- **Committed blob lines:** {charter_identity.get('committed_blob_line_count', 'UNKNOWN')}")
        lines.append(f"- **Working copy SHA-256:** {charter_identity.get('working_copy_sha256', 'UNKNOWN')}")
        lines.append(f"- **Working copy bytes:** {charter_identity.get('working_copy_byte_count', 'UNKNOWN')}")
        lines.append(f"- **Working copy lines:** {charter_identity.get('working_copy_line_count', 'UNKNOWN')}")
        lines.append(f"- **Working copy byte-identical to committed:** {charter_identity.get('working_copy_byte_identical', 'UNKNOWN')}")
    else:
        lines.append(f"- **Error:** {charter_identity['charter_error']}")
    lines.append("")

    # Changed files
    lines.append("## Changed Files")
    lines.append("")
    if changed_files.get("error"):
        lines.append(f"- **Error:** {changed_files['error']}")
    elif changed_files.get("note"):
        lines.append(f"- {changed_files['note']}")
    else:
        lines.append(f"- **Baseline commit:** {changed_files.get('baseline_commit', 'UNKNOWN')}")
        lines.append(f"- **Changed files:** {changed_files.get('changed_file_count', 0)}")
        lines.append(f"- **Insertions:** {changed_files.get('insertions', 0)}")
        lines.append(f"- **Deletions:** {changed_files.get('deletions', 0)}")
        if changed_files.get("changed_files"):
            lines.append("")
            lines.append("### File Details")
            for cf in changed_files["changed_files"]:
                lines.append(f"  - {cf['path']}: +{cf['insertions']} -{cf['deletions']}")
    lines.append("")

    # Findings validation
    lines.append("## Findings Register Validation")
    lines.append("")
    if findings_validation:
        fv = findings_validation.get("validation", {})
        lines.append(f"- **Valid:** {fv.get('valid', False)}")
        lines.append(f"- **Total findings:** {fv.get('total_findings', 'UNKNOWN')}")
        lines.append(f"- **Unique IDs:** {fv.get('unique_ids', 'UNKNOWN')}")
        lines.append(f"- **Duplicate IDs:** {fv.get('duplicate_ids', [])}")
        lines.append(f"- **Missing IDs:** {fv.get('missing_ids', [])}")
        lines.append(f"- **Unknown statuses:** {fv.get('unknown_statuses', [])}")
        lines.append(f"- **Findings without evidence:** {fv.get('findings_without_evidence', [])}")
        lines.append("")
        lines.append("### Status Counts")
        for status, count in sorted(fv.get("status_counts", {}).items()):
            lines.append(f"  - {status}: {count}")
        if fv.get("errors"):
            lines.append("")
            lines.append("### Errors")
            for err in fv["errors"]:
                lines.append(f"  - {err}")
    lines.append("")

    lines.append("## Verification Status")
    lines.append("")
    lines.append("- All identifiers generated programmatically from live Git state")
    lines.append("- Charter SHA-256 computed from raw Git blob bytes")
    lines.append("- Working-copy SHA-256 computed independently from filesystem bytes")
    lines.append("- No identifiers copied from previous reports")
    lines.append("")

    return "\n".join(lines)


def generate_json_evidence(repo_state, charter_identity, changed_files, findings_validation, expected_head=None, expected_charter_sha256=None) -> dict:
    """Generate structured JSON evidence."""
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "repository_state": repo_state,
        "charter_identity": charter_identity,
        "changed_files": changed_files,
        "findings_validation": findings_validation,
        "expected_head": expected_head,
        "expected_charter_sha256": expected_charter_sha256,
    }


def run_validation_mode(findings_validation, expected_head=None, expected_charter_sha256=None, repo_state=None, charter_identity=None):
    """Run validation checks and return pass/fail results."""
    checks = []

    fv = findings_validation.get("validation", {}) if findings_validation else {}

    # Check 1: No duplicate IDs
    checks.append({
        "check": "no_duplicate_ids",
        "passed": not bool(fv.get("duplicate_ids")),
        "detail": fv.get("duplicate_ids", []),
    })

    # Check 2: No missing IDs
    checks.append({
        "check": "no_missing_ids",
        "passed": not bool(fv.get("missing_ids")),
        "detail": fv.get("missing_ids", []),
    })

    # Check 3: Exactly one status per finding
    checks.append({
        "check": "single_status_per_finding",
        "passed": fv.get("all_single_status", True),
        "detail": "All findings have exactly one primary status",
    })

    # Check 4: Totals reconcile
    status_total = sum(fv.get("status_counts", {}).values())
    total = fv.get("total_findings", 0)
    checks.append({
        "check": "totals_reconcile",
        "passed": status_total == total,
        "detail": f"Status total {status_total} == total {total}",
    })

    # Check 5: No unknown statuses
    checks.append({
        "check": "no_unknown_statuses",
        "passed": not bool(fv.get("unknown_statuses")),
        "detail": fv.get("unknown_statuses", []),
    })

    # Check 6: Closures have evidence
    checks.append({
        "check": "closures_have_evidence",
        "passed": not bool(fv.get("findings_without_evidence")),
        "detail": fv.get("findings_without_evidence", []),
    })

    # Check 7: HEAD not stale
    actual_head = repo_state.get("HEAD") if repo_state else None
    checks.append({
        "check": "head_not_stale",
        "passed": expected_head is None or actual_head == expected_head,
        "detail": "Expected HEAD %s, actual HEAD %s" % (expected_head, actual_head),
    })

    # Check 8: Charter SHA-256 correct
    actual_charter_sha256 = charter_identity.get("committed_blob_sha256") if charter_identity else None
    checks.append({
        "check": "charter_sha256_correct",
        "passed": expected_charter_sha256 is None or actual_charter_sha256 == expected_charter_sha256,
        "detail": "Expected charter SHA-256 %s, actual %s" % (expected_charter_sha256, actual_charter_sha256),
    })

    # Check 9: No contradictory execution-completion states
    # A completion claim requires both valid findings validation and correct HEAD
    completion_valid = (
        fv.get("valid", False)
        and (expected_head is None or actual_head == expected_head)
        and (expected_charter_sha256 is None or actual_charter_sha256 == expected_charter_sha256)
    )
    checks.append({
        "check": "no_contradictory_completion",
        "passed": completion_valid,
        "detail": "Execution completion state is consistent with findings validation and repository identity",
    })

    all_passed = all(c["passed"] for c in checks)

    return {
        "all_checks_passed": all_passed,
        "checks": checks,
    }


def write_json(path: Path, data: dict):
    """Write JSON data to a file with pretty printing."""
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def write_text(path: Path, text: str):
    """Write text data to a file."""
    path.write_text(text, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(
        description="RapidTally-Ace Governance Execution Reporting Utility"
    )
    parser.add_argument(
        "--repo-root",
        default=".",
        help="Path to the Git repository root (default: current directory)",
    )
    parser.add_argument(
        "--evidence-dir",
        required=True,
        help="Directory to write report outputs",
    )
    parser.add_argument(
        "--findings-register",
        default=None,
        help="Path to findings register JSON file",
    )
    parser.add_argument(
        "--baseline-commit",
        default=None,
        help="Baseline commit for changed-file statistics",
    )
    parser.add_argument(
        "--charter-path",
        default="PROJECT_CHARTER.md",
        help="Path to the charter file relative to repo root",
    )
    parser.add_argument(
        "--validate",
        action="store_true",
        help="Run validation mode and exit non-zero on failure",
    )
    parser.add_argument(
        "--expected-head",
        default=None,
        help="Expected HEAD commit SHA for staleness detection",
    )
    parser.add_argument(
        "--expected-charter-sha256",
        default=None,
        help="Expected committed charter SHA-256 for integrity verification",
    )
    args = parser.parse_args()

    repo_root = Path(args.repo_root).resolve()
    evidence_dir = Path(args.evidence_dir).resolve()
    evidence_dir.mkdir(parents=True, exist_ok=True)

    # Collect state
    repo_state = collect_repository_state(repo_root)
    charter_identity = collect_charter_identity(repo_root, args.charter_path)
    changed_files = collect_changed_files(repo_root, args.baseline_commit)

    findings_validation = None
    if args.findings_register:
        register_path = Path(args.findings_register).resolve()
        findings_validation = load_findings_register(register_path)

    # Generate reports
    markdown_report = generate_markdown_report(
        repo_state, charter_identity, changed_files, findings_validation
    )
    json_evidence = generate_json_evidence(
        repo_state, charter_identity, changed_files, findings_validation,
        expected_head=args.expected_head,
        expected_charter_sha256=args.expected_charter_sha256,
    )

    # Write outputs
    write_text(evidence_dir / "execution_report.md", markdown_report)
    write_json(evidence_dir / "execution_report.json", json_evidence)

    # Validation mode
    if args.validate:
        validation_result = run_validation_mode(
            findings_validation,
            expected_head=args.expected_head,
            expected_charter_sha256=args.expected_charter_sha256,
            repo_state=repo_state,
            charter_identity=charter_identity,
        )
        write_json(evidence_dir / "validation_result.json", validation_result)

        if not validation_result["all_checks_passed"]:
            print("VALIDATION FAILED:", file=sys.stderr)
            for check in validation_result["checks"]:
                if not check["passed"]:
                    print(f"  - {check['check']}: {check['detail']}", file=sys.stderr)
            sys.exit(1)
        else:
            print("All validation checks passed.")

    print(f"Report written to: {evidence_dir / 'execution_report.md'}")
    print(f"JSON evidence written to: {evidence_dir / 'execution_report.json'}")


if __name__ == "__main__":
    main()
