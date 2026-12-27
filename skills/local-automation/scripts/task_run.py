#!/usr/bin/env python3
"""List tasks, inventory local skills, or launch an explicitly supplied executable."""

import argparse
import json
import os
from pathlib import Path
import stat
import sys


ROOT = Path(__file__).absolute().parents[2]
OPTIONAL = {
    "search-plan": "生成搜索计划",
    "asr-plan": "生成语音识别计划",
    "media-file": "转写本地媒体",
    "media-url": "下载并转写链接中的媒体",
    "media-download": "仅下载媒体",
}
TASKS = {"system-check": "只读统计 Skill 与脚本", **OPTIONAL}


class Parser(argparse.ArgumentParser):
    def error(self, message):
        # Arguments may include private paths or URLs.
        self.exit(2, '{"error": "invalid arguments, see --help"}\n')


def directory_arg(value):
    if not value.strip():
        raise argparse.ArgumentTypeError("expected a directory")
    return Path(value)


def parse_args(argv):
    parser = Parser(prog="task_run.py", description=__doc__)
    commands = parser.add_subparsers(dest="task")
    listing = commands.add_parser("list", help="列出任务或检查指定入口", allow_abbrev=False)
    listing.add_argument("probe", nargs="?", choices=OPTIONAL)
    listing.add_argument("--entry", type=Path)
    check = commands.add_parser("system-check", help=TASKS["system-check"], allow_abbrev=False)
    check.add_argument("--root", type=directory_arg, default=ROOT)
    check.add_argument("--catalog", action="store_true")
    for name, description in OPTIONAL.items():
        task = commands.add_parser(name, help=description, allow_abbrev=False)
        task.add_argument("--entry", type=Path, help="可信本地可执行文件的绝对路径")
        task.add_argument("args", nargs=argparse.REMAINDER, help="用 -- 分隔外部参数")
    args = parser.parse_args(argv or ["list"])
    if args.task == "list" and args.entry and not args.probe:
        parser.error("missing task")
    if args.task in OPTIONAL and args.args and args.args[0] != "--":
        parser.error("missing --")
    return args


def mode(path):
    try:
        return path.lstat().st_mode
    except FileNotFoundError:
        return 0


def real_parents(path):
    return all(stat.S_ISDIR(mode(parent)) for parent in reversed(path.parents))


def available(entry):
    if entry is None or not entry.is_absolute():
        return False
    try:
        return real_parents(entry) and stat.S_ISREG(mode(entry)) and os.access(entry, os.X_OK)
    except OSError:
        return False


def inventory(root, catalog):
    root = root.absolute()
    if not real_parents(root) or not stat.S_ISDIR(mode(root)):
        raise OSError("invalid directory")
    skills = []
    for folder in sorted(root.iterdir()):
        if folder.name.startswith(".") or not stat.S_ISDIR(mode(folder)):
            continue
        if not stat.S_ISREG(mode(folder / "SKILL.md")):
            continue
        scripts = folder / "scripts"
        names = []
        if stat.S_ISDIR(mode(scripts)):
            names = sorted(
                path.name for path in scripts.iterdir()
                if not path.name.startswith(".")
                and path.suffix in {".py", ".sh", ".js", ".mjs", ".ts"}
                and stat.S_ISREG(mode(path))
            )
        skills.append({"name": folder.name, "scripts": names})
    result = {"skills": len(skills), "scripts": sum(len(row["scripts"]) for row in skills)}
    if catalog:
        result["catalog"] = skills
    return result


def main(argv=None):
    args = parse_args(sys.argv[1:] if argv is None else argv)
    if args.task == "list":
        result = [
            {"task": name, "description": description,
             "available": name == "system-check" or available(args.entry)}
            for name, description in TASKS.items()
            if not args.probe or args.probe == name
        ]
    elif args.task == "system-check":
        try:
            result = inventory(args.root, args.catalog)
        except OSError:
            print('{"error": "cannot inspect directory"}', file=sys.stderr)
            return 1
    else:
        if not available(args.entry):
            print(json.dumps({"task": args.task, "error": "unavailable"}), file=sys.stderr)
            return 1
        try:
            os.execv(str(args.entry), [str(args.entry), *args.args[1:]])
        except OSError:
            print('{"error": "cannot start executable"}', file=sys.stderr)
            return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
