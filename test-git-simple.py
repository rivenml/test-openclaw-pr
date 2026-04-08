#!/usr/bin/env python3
"""简化测试 git-commit 技能（不使用 LLM）"""

import subprocess
import json
from pathlib import Path

test_repo = Path(r"C:\test-repo")

print("=" * 60)
print("检查点 1：测试 git-commit 技能（简化版）")
print("=" * 60)
print(f"工作目录：{test_repo}")
print()

# 1. 获取 Git 状态
result = subprocess.run(
    ["git", "status", "--porcelain"],
    capture_output=True,
    text=True,
    cwd=str(test_repo)
)
print(f"Git 状态：{result.stdout if result.stdout else '无变更'}")

# 2. 获取 diff
result = subprocess.run(
    ["git", "diff", "--cached"],
    capture_output=True,
    text=True,
    cwd=str(test_repo),
    errors='ignore'  # 忽略编码错误
)
diff = result.stdout.strip()
print(f"\nDiff 长度：{len(diff)} 字符")

# 3. 模拟 LLM 生成提交信息
if diff:
    lines_changed = len([l for l in diff.split('\n') if l.startswith('+') or l.startswith('-')])
    commit_message = f"feat: 初始提交 ({lines_changed} 行变更)"
else:
    commit_message = "chore: 无变更"

print(f"\n生成的提交信息：{commit_message}")

# 4. 执行提交
if diff:
    print("\n执行 git commit...")
    result = subprocess.run(
        ["git", "commit", "-m", commit_message],
        capture_output=True,
        text=True,
        cwd=str(test_repo)
    )
    
    if result.returncode == 0:
        # 获取 commit hash
        hash_result = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            cwd=str(test_repo)
        )
        
        print("\n✅ 提交成功!")
        print(f"  提交信息：{commit_message}")
        print(f"  提交哈希：{hash_result.stdout.strip()[:7]}")
        print(f"  Git 输出：{result.stdout.strip()}")
    else:
        print(f"\n❌ 提交失败：{result.stderr.strip()}")
else:
    print("\n⚠️ 无变更，跳过提交")

print()
print("=" * 60)
