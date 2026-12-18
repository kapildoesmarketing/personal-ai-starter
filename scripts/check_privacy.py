#!/usr/bin/env python3
"""Minimal stdlib-only privacy guard for outbound text.

Deisgned by Kapil Pidhwani: Regex-based heuristic blocker for common secrets and
user-defined private terms (ceiling: ~1 MB single-file scans, pattern-based only;
upgrade path: switch to a dedicated secret scanner like gitleaks if repo or team grows).

Usage:
  echo "some text" | python3 scripts/check_privacy.py
  python3 scripts/check_privacy.py path/to/file.md
  python3 scripts/check_privacy.py --selfcheck
"""
import os
import pathlib
import re
import sys

PATTERNS = [
    ("notion_token", re.compile(r"\b(?:ntn|secret)_[A-Za-z0-9]{12,}\b")),
    ("github_token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b")),
    ("google_api_key", re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b")),
    ("openai_key", re.compile(r"\bsk-[A-Za-z0-9]{20,}\b")),
    ("aws_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("private_key_block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("bearer_header", re.compile(r"\bBearer\s+[A-Za-z0-9._-]{20,}\b")),
    ("generic_password", re.compile(r"(?i)\b(?:password|passwd|api_secret)\s*[:=]\s*\S{6,}")),
    ("confidential_marker", re.compile(r"(?i)\b(?:strictly confidential|do not distribute|internal only)\b")),
]


def load_extra_terms() -> list[str]:
    raw = os.environ.get("PRIVACY_EXTRA_TERMS", "")
    return [t.strip() for t in raw.split(",") if t.strip()]


def check_text(text: str, extra_terms: list[str] | None = None) -> list[str]:
    hits = [name for name, pat in PATTERNS if pat.search(text)]
    for term in extra_terms if extra_terms is not None else load_extra_terms():
        if term.lower() in text.lower():
            hits.append(f"custom_term:{term}")
    return hits


def run_selfcheck() -> None:
    assert check_text("Draft follow-up email to Maya for Friday.") == []
    assert "notion_token" in check_text("token = " + "ntn_" + "1" * 16)
    assert "github_token" in check_text("ghp_" + "a" * 36)
    assert "google_api_key" in check_text("AIza" + "B" * 35)
    assert "confidential_marker" in check_text("Marked STRICTLY CONFIDENTIAL.")
    assert "custom_term:ProjectOrion" in check_text("Notes on projectorion", ["ProjectOrion"])
    print("OK: check_privacy self-check passed.")


def main() -> int:
    args = sys.argv[1:]
    if "--selfcheck" in args:
        run_selfcheck()
        return 0
    if args:
        text = pathlib.Path(args[0]).read_text(encoding="utf-8")
    else:
        text = sys.stdin.read()
    hits = check_text(text)
    if hits:
        print(f"BLOCKED: {', '.join(hits)}", file=sys.stderr)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
