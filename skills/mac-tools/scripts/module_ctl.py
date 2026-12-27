#!/usr/bin/env python3
"""Read-only macOS command lookup. No candidate is executed."""
import argparse
import json
import os
import sys
from pathlib import Path

SYSTEM = tuple(map(Path, ("/usr/bin", "/bin", "/usr/sbin", "/sbin")))


def eligible(path):
    return (path.is_absolute() and ".." not in path.parts and str(path).isprintable()
            and not any(p.casefold() in {"volumes", "cloudstorage"} for p in path.parts))


def directories():
    current = [Path(item) for item in os.get_exec_path() if item.startswith("/")]
    extra = [Path.home() / ".local/bin", Path.home() / "bin",
             Path("/opt/homebrew/bin"), Path("/opt/homebrew/sbin"),
             Path("/usr/local/bin"), Path("/usr/local/sbin"), *SYSTEM]
    for folder in dict.fromkeys(current + extra):
        if not eligible(folder):
            continue
        try:
            if eligible(folder.resolve(strict=True)) and folder.is_dir():
                yield folder, folder in current
        except (OSError, RuntimeError):
            continue


def command_name(name):
    if not name or name in {".", ".."} or "/" in name or not name.isprintable():
        raise argparse.ArgumentTypeError("请只给命令名，不要带路径或参数")
    return name


def lookup(names=(), query="", system=False):
    hits = {}
    for folder, on_path in directories():
        if not (names or query or system) and folder in SYSTEM:
            continue
        try:
            entries = names or os.listdir(folder)
        except OSError:
            continue
        for name in entries:
            if not names and (name.startswith(".") or query.casefold() not in name.casefold()):
                continue
            path = folder / name
            if not eligible(path):
                continue
            try:
                target = path.resolve(strict=True)
                if not eligible(target) or not target.is_file() or not os.access(path, os.X_OK):
                    continue
            except (OSError, RuntimeError):
                continue
            hits.setdefault(name, []).append(
                dict(path=str(path), target=str(target), on_path=on_path))
    return hits


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    listing = sub.add_parser("list", help="按名称筛选可执行文件")
    listing.add_argument("query", nargs="?", default="")
    listing.add_argument("--system", action="store_true", help="无关键词时也列出系统目录")
    listing.add_argument("--json", action="store_true")
    for action in ("where", "resolve"):
        sub.add_parser(action).add_argument("name", type=command_name)
    sub.add_parser("check").add_argument("names", nargs="+", type=command_name)
    args = parser.parse_args()
    if args.action == "list":
        hits = lookup(query=args.query, system=args.system)
        if args.json:
            print(json.dumps(hits, ensure_ascii=False, sort_keys=True))
        else:
            for name in sorted(hits):
                print(name, hits[name][0]["path"], sep="\t")
        return 0 if hits else 1
    names = list(dict.fromkeys(args.names)) if args.action == "check" else [args.name]
    hits = lookup(names)
    for name in names:
        if name not in hits:
            print(f"未找到可执行文件 {name}", file=sys.stderr)
        elif args.action == "where":
            for item in hits[name]:
                print("PATH" if item["on_path"] else "候选", item["path"], "→", item["target"])
        elif args.action == "resolve":
            print(hits[name][0]["path"])
        else:
            print(name, hits[name][0]["path"], sep="\t")
    return 0 if len(hits) == len(names) else 1


if __name__ == "__main__":
    sys.exit(main())
