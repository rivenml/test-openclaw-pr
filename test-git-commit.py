#!/usr/bin/env python3
"""测试 git-commit 技能"""

import sys
import os
import subprocess
import json
from pathlib import Path

# 设置工作目录为测试仓库
test_repo = Path(r"C:\test-repo")
os.chdir(str(test_repo))

# 直接执行 commit_helper.py 脚本
commit_helper = Path(r"C:\Users\tc\.openclaw\workspace\skills\git-commit\commit_helper.py")

print("=" * 60)
print("检查点 1：测试 git-commit 技能")
print("=" * 60)
print(f"工作目录：{test_repo}")
print(f"Git 状态：")

# 显示 Git 状态
result = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True)
print(result.stdout if result.stdout else "无变更")
print()

print("执行 git-commit 技能...")
print()

# 执行脚本
result = subprocess.run(
    [sys.executable, str(commit_helper)],
    capture_output=True,
    text=True,
    cwd=str(test_repo)
)

print("输出:")
print(result.stdout)

if result.stderr:
    print("错误:")
    print(result.stderr)

print()
print("=" * 60)

# 解析结果
try:
    output = json.loads(result.stdout.strip())
    if output.get("success"):
        print("✅ 提交成功!")
        print(f"  提交信息：{output.get('commit_message')}")
        print(f"  提交哈希：{output.get('commit_hash')}")
        print(f"  变更文件：{output.get('files_changed')}")
    else:
        print("❌ 提交失败")
        print(f"  错误：{output.get('error')}")
except:
    print("无法解析输出")

print("=" * 60)
