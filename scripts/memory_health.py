#!/usr/bin/env python3
"""MEMORY.md 只读健康检查: 容量上限 + 引用文件是否存在。

用法: python3 memory_health.py <MEMORY.md路径> [--max-lines 70] [--max-chars 3000]
引用检查: 提取反引号内的 .md 路径, 相对 MEMORY.md 所在目录与 ~/ 解析;
带 <占位符> 的跳过。超限或死链退出码 1。
"""
import re
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    path = Path(sys.argv[1]).expanduser()
    max_lines, max_chars = 70, 3000
    for flag, name in (("--max-lines", "lines"), ("--max-chars", "chars")):
        if flag in sys.argv:
            value = int(sys.argv[sys.argv.index(flag) + 1])
            if name == "lines":
                max_lines = value
            else:
                max_chars = value
    text = path.read_text(encoding="utf-8")
    lines = text.count("\n") + (0 if text.endswith("\n") or not text else 1)
    chars = len(text)
    problems = []
    print(f"{path.name}: {lines}/{max_lines} 行, {chars}/{max_chars} 字符")
    if lines > max_lines:
        problems.append("行数超限")
    if chars > max_chars:
        problems.append("字符超限")
    refs = sorted(set(re.findall(r"`([^`<>*]+\.md)`", text)))
    for ref in refs:
        # 裸文件名按场景/规则目录解析 (MEMORY 索引的常见写法)
        candidates = [
            Path(ref).expanduser(),
            path.parent / ref,
            Path.home() / ref,
            Path.home() / "memory" / "scenes" / ref,
            Path.home() / "memory" / "rules" / ref,
        ]
        if not any(c.exists() for c in candidates):
            print(f"[死链] {ref}")
            problems.append(f"死链:{ref}")
    print("结果:", "；".join(problems) if problems else "正常")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
