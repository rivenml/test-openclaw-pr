#!/usr/bin/env python3
# encoding: utf-8
"""测试 git-commit 技能 v2（避免 GBK 问题）"""

import subprocess
import json
from pathlib import Path

test_repo = Path(r"C:\test-repo")

print("=" * 60)
print("Checkpoint 1: Testing git-commit skill")
print("=" * 60)
print("Work dir:", test_repo)
print()

# Get Git status
result = subprocess.run(
    ["git", "status", "--porcelain"],
    capture_output=True,
    text=True,
    cwd=str(test_repo),
    errors='ignore'
)
print("Git status:", result.stdout if result.stdout else "No changes")

# Get diff
result = subprocess.run(
    ["git", "diff", "--cached"],
    capture_output=True,
    text=True,
    cwd=str(test_repo),
    errors='ignore'
)
diff = result.stdout.strip()
print("Diff length:", len(diff), "chars")

# Generate commit message
if diff:
    lines_changed = len([l for l in diff.split('\n') if l.startswith('+') or l.startswith('-')])
    commit_message = f"feat: initial commit ({lines_changed} lines)"
else:
    commit_message = "chore: no changes"

print("Commit message:", commit_message)

# Execute commit
if diff:
    print("Executing git commit...")
    result = subprocess.run(
        ["git", "commit", "-m", commit_message],
        capture_output=True,
        text=True,
        cwd=str(test_repo)
    )
    
    if result.returncode == 0:
        hash_result = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            cwd=str(test_repo)
        )
        
        print()
        print("[SUCCESS] Commit successful!")
        print("  Message:", commit_message)
        print("  Hash:", hash_result.stdout.strip()[:7])
        print("  Output:", result.stdout.strip())
    else:
        print()
        print("[FAILED] Commit failed:", result.stderr.strip())
else:
    print()
    print("[SKIP] No changes to commit")

print()
print("=" * 60)
