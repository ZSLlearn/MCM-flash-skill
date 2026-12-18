#!/usr/bin/env python3
"""
内部链接检查（skill 自检）

检查 SKILL.md / playbooks/*.md / project_state.template.md 里引用的文件路径是否存在：
- Markdown 链接 [text](path)
- 反引号里的路径（playbooks/…、references/…、tools/…、scripts/…、assets/…）

用法:
    python check_links.py [--root <SKILL_ROOT>] [--all]

退出码:
    0 = 没有失效链接
    1 = 存在失效链接
"""
import argparse
import re
import sys
from pathlib import Path

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
BACKTICK_RE = re.compile(r"`([^`]+)`")
PREFIXES = ("playbooks/", "references/", "tools/", "scripts/", "assets/")
SKIP_CHARS = set("*<>{}…")


def iter_md_files(root: Path, scan_all: bool):
    if scan_all:
        # tools/ 下的子 skill 用各自的相对路径约定，不在此检查范围
        for p in sorted(root.rglob("*.md")):
            if "tools" not in p.relative_to(root).parts:
                yield p
        return
    yield root / "SKILL.md"
    yield root / "project_state.template.md"
    pb = root / "playbooks"
    if pb.exists():
        yield from sorted(pb.glob("*.md"))


def is_candidate(path_text: str) -> bool:
    if any(ch in path_text for ch in SKIP_CHARS):
        return False
    if path_text.startswith(("http://", "https://", "mailto:", "#")):
        return False
    return path_text.startswith(PREFIXES)


def backtick_paths(content: str, root: Path):
    """从反引号内容里提取 skill 内部路径（跳过 PROJECT_ROOT/ 裸文件名）。"""
    for part in re.split(r"\s+/\s+|,\s*", content.strip()):
        part = part.strip().strip("()").strip()
        if not is_candidate(part):
            continue
        # 命令样式的反引号（如 "tools/.../x.py convert ..."）：取首个空白前的路径
        head = part.split()[0]
        if (root / head).exists():
            yield head
        elif (root / part).exists():
            yield part
        else:
            yield head  # 让失效检查报告出来


def strip_code_fences(text: str) -> str:
    return re.sub(r"```.*?```", " ", text, flags=re.S)


def check(root: Path, scan_all: bool):
    missing = []
    checked = 0
    for md in iter_md_files(root, scan_all):
        if not md.exists():
            continue
        text = strip_code_fences(md.read_text(encoding="utf-8", errors="ignore"))
        refs = set()

        for m in LINK_RE.finditer(text):
            target = m.group(1).strip().split("#")[0].strip()
            if target and not target.startswith(("http://", "https://", "mailto:")):
                refs.add(("markdown", target))

        for m in BACKTICK_RE.finditer(text):
            for token in backtick_paths(m.group(1), root):
                refs.add(("path", token))

        for kind, target in sorted(refs):
            if kind == "markdown":
                candidate = (md.parent / target).resolve()
            else:
                candidate = (root / target).resolve()
            checked += 1
            if not candidate.exists():
                missing.append((md.relative_to(root).as_posix(), target))
    return checked, missing


def main():
    parser = argparse.ArgumentParser(description="检查 skill 内部文档引用的文件是否存在")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[3]),
                        help="skill 根目录（默认自动推断）")
    parser.add_argument("--all", action="store_true", help="扫描全部 *.md（默认只扫入口与 playbooks）")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    if not (root / "SKILL.md").exists():
        print(f"[FAIL] 根目录没有 SKILL.md：{root}")
        sys.exit(1)

    checked, missing = check(root, args.all)
    if missing:
        print(f"[FAIL] 发现 {len(missing)} 个失效引用（共检查 {checked} 个）：")
        for src, target in missing:
            print(f"  - {src} -> {target}")
        sys.exit(1)
    print(f"[PASS] 检查 {checked} 个引用，全部存在")


if __name__ == "__main__":
    main()
