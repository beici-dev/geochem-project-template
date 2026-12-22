#!/usr/bin/env python3
"""从模板生成一个新的地球化学项目。

用法:
    python3 create_project.py my-project [目标目录]

模板里的占位符：{{PROJECT_NAME}}、{{DATE}}、{{YEAR}}。
"""
from __future__ import annotations

import re
import shutil
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE / "template"


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    name = argv[0]
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", name) or ".." in name:
        print(f"项目名不合法：{name!r}（仅允许字母、数字、点、下划线、连字符，且不以点开头）",
              file=sys.stderr)
        return 2
    target = Path(argv[1] if len(argv) > 1 else name).expanduser().resolve()
    if target == HERE or target == TEMPLATE or TEMPLATE in target.parents:
        print(f"目标目录不能位于模板目录内：{target}", file=sys.stderr)
        return 2
    if target.exists() and any(target.iterdir()):
        print(f"目标目录非空：{target}", file=sys.stderr)
        return 2

    today = date.today()
    subs = {
        "{{PROJECT_NAME}}": name,
        "{{DATE}}": today.isoformat(),
        "{{YEAR}}": str(today.year),
    }

    target.mkdir(parents=True, exist_ok=True)
    for src in sorted(TEMPLATE.rglob("*")):
        rel = src.relative_to(TEMPLATE)
        dst = target / rel
        if src.is_dir():
            dst.mkdir(parents=True, exist_ok=True)
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.name == ".gitkeep":
            dst.touch()
            continue
        raw = src.read_bytes()
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            shutil.copyfile(src, dst)
            continue
        for key, value in subs.items():
            text = text.replace(key, value)
        dst.write_text(text, encoding="utf-8")

    print(f"已创建：{target}")
    print("下一步：")
    print(f"  cd {target}")
    print("  看 README，然后 make test")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
