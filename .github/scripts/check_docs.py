#!/usr/bin/env python3
"""文档自检：确保仓库里的 markdown 不是空壳、有标题、内部链接不 404。

检查项
------
1. 每个 .md 文件非空（> 50 字节）
2. 每个 .md 有一级标题（# 开头）
3. 所有相对路径链接指向的文件真实存在

不检查外链（外链失效与否不受本仓库控制，会在 CI 里制造假红）。
"""
import os
import re
import sys

LINK = re.compile(r"\]\((\S+?)\)")
H1 = re.compile(r"^#\s+\S", re.M)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def md_files():
    out = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in (".git", "node_modules", ".github")]
        for f in filenames:
            if f.lower().endswith((".md", ".mdx")):
                out.append(os.path.join(dirpath, f))
    return sorted(out)


def main():
    files = md_files()
    if not files:
        print("没有找到任何 markdown 文件")
        return 1

    problems = []
    checked_links = 0

    for path in files:
        rel = os.path.relpath(path, ROOT)
        with open(path, encoding="utf-8", errors="replace") as f:
            text = f.read()

        if len(text.strip()) < 50:
            problems.append(f"[空文件] {rel}")

        if not H1.search(text):
            problems.append(f"[缺一级标题] {rel}")

        base = os.path.dirname(path)
        for m in LINK.finditer(text):
            target = m.group(1).split("#")[0]
            if not target or target.startswith(("http://", "https://", "mailto:", "tel:", "www.")):
                continue
            checked_links += 1
            resolved = os.path.normpath(os.path.join(base, target))
            if not os.path.exists(resolved):
                problems.append(f"[断链] {rel} -> {target}")

    print(f"扫描 {len(files)} 个 markdown 文件，检查 {checked_links} 条内部链接")

    if problems:
        print(f"\n发现 {len(problems)} 个问题：")
        for p in problems:
            print("  " + p)
        return 1

    print("全部通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
