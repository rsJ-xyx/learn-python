# day20.py —— W3 / D6
# 主题：综合项目 v1 —— 文件整理器（pathlib + argparse + logging + dry-run）
#
# 把 day16 的功能包装成一个真正能天天用的命令行工具：
#
#   python day20.py organize "C:\Users\alin\Downloads"          # 先看计划
#   python day20.py organize "C:\Users\alin\Downloads" --apply  # 真的执行
#   python day20.py stats "C:\Users\alin\Downloads"
#
# 要求：
#   - 默认 dry-run，要移文件必须显式加 --apply（防手滑）
#   - 日志写到文件 cleaner.log，终端只输出结果
#   - --verbose 打开 debug 日志
#
#   python day20.py --help
#   python day20.py

import argparse
import logging
import sys
from pathlib import Path

# 分类规则：改这里就能改行为，不用改代码
RULES = {
    ".jpg": "images", ".jpeg": "images", ".png": "images", ".gif": "images",
    ".txt": "docs", ".md": "docs", ".pdf": "docs", ".docx": "docs",
    ".py": "code", ".js": "code", ".html": "code", ".css": "code",
    ".zip": "archives", ".rar": "archives", ".7z": "archives",
    ".ppt": "PPT", ".pptx": "PPT"
}
DEFAULT_TARGET = "others"


# ---------------------------------------------------------------- Q1
# 写 classify(filename, rules=RULES) -> 分类目录名
#   取后缀（小写）查 rules；查不到返回 DEFAULT_TARGET
#   没有后缀（如 "README"）也返回 DEFAULT_TARGET
def classify(filename, rules=RULES):
    category = rules.get(Path(filename).suffix.lower(), DEFAULT_TARGET)
    return category


# ---------------------------------------------------------------- Q2
# 写 plan_moves(root, rules=RULES) -> list[tuple[Path, Path]]
#   只处理 root 第一层的**文件**（跳过目录）
#   目标 = root / 分类名 / 文件名
#   目标已存在时跳过这一条（不覆盖）
#   返回 [(源路径, 目标路径), ...]
def plan_moves(root, rules=RULES):
    moves = []
    for path in list(root.iterdir()):
        if path.is_dir():
            continue

        category = classify(path.name, rules)
        target = root / category / path.name

        if target.exists():
            print(f"目标已存在:{target}")
            continue
        moves.append((path, target))

    return moves


# ---------------------------------------------------------------- Q3
# 写 apply_moves(moves, dry_run=True, logger=None) -> int
#   dry_run=True：逐条 logger.info("将移动: %s -> %s")，不真的动，返回 0
#   dry_run=False：目标目录不存在就 mkdir(parents=True, exist_ok=True)，
#                  然后 src.rename(dst)，返回成功条数
#   单条失败（如权限不足）要 catch OSError 记日志并继续，不能整个程序崩
def apply_moves(moves, dry_run=True, logger=None):
    log = logger or logging.getLogger(__name__)
    if dry_run:
        for src, target in moves:
            log.info(f"将移动: {src} -> {target}")
        return 0
    else:
        count = 0
        for src, target in moves:
            try:
                target.parent.mkdir(parents=True, exist_ok=True)
                src.rename(target)
            except OSError as e:
                log.error(f"出现错误:{e}")
            else:
                count += 1
        return count


# ---------------------------------------------------------------- Q4
# 写 stats(root) -> dict[str, int]
#   统计第一层每个后缀的文件数（没有后缀记 "[no ext]"）
#   返回按数量降序的 dict
def stats(root):
    suffix_dict = {}
    for p in list(root.iterdir()):
        if not p.is_file():
            continue

        ext = p.suffix.lower() or "[no ext]"
        suffix_dict[ext] = suffix_dict.get(ext, 0) + 1

    sorted_dict = dict(sorted(suffix_dict.items(),key=lambda x:x[1], reverse=True))
    return sorted_dict



# ---------------------------------------------------------------- Q5
# 写 build_parser() / main(argv=None) -> int：
#   subparser：organize <root> [--apply] / stats <root>
#   全局：-v/--verbose
#   main 里：logging.basicConfig(filename="cleaner.log", level=..., format=...)
#            然后按命令分发，返回 0 或 1
def build_parser():
    parser = argparse.ArgumentParser()
    parser.add_argument("-v", "--verbose", action="store_true")

    subparsers = parser.add_subparsers(dest="command")

    organize_parser = subparsers.add_parser("organize")
    organize_parser.add_argument("files")
    organize_parser.add_argument("--apply",action="store_true")

    stats_parser = subparsers.add_parser("stats")
    stats_parser.add_argument("files")

    return parser

def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    logging.basicConfig(
        filename="cleaner.log",
        encoding="utf-8",
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")

    if args.command == "organize":
        moves = plan_moves(Path(args.files))
        count = apply_moves(moves, dry_run=not args.apply)
        print(count)
        return 0
    elif args.command == "stats":
        print(stats(Path(args.files)))
        return 0
    return 1


# ---------------------------------------------------------------- Q6（思考题，只写注释）
# 这个工具要"每天都能用"，还差什么？
# 提示：不进 PATH 就得写完整路径；每次手动跑 vs 定时任务（Windows 任务计划程序）。
"""
1调用入口：不再需要写长命令
现在必须 python C:\...\learn-python-2026\week03\day20.py organize ...，太长了。
做法：做一个 cleaner.cmd / .bat 或 PowerShell 包装脚本放进 PATH；或者用 pip install -e . + console_scripts 注册成 cleaner 命令；或者用 python -m 方式加别名。
目录本省不是 PATH，所以不能直接敲 day20.py。

2自动化：不用每次手动跑
用 Windows 任务计划程序（Task Scheduler）定时运行，比如每天 22:00 整理 Downloads；
或者用 watchdog 监听目录变化自动触发；
注意定时任务的工作目录可能不是仓库根，所以 cleaner.log 要用绝对路径（如 Path.home() / "cleaner.log"），否则日志可能写到别处。
"""

# ================================================================ 自测
if __name__ == "__main__":
    if len(sys.argv) > 1:
        raise SystemExit(main())

    import tempfile

    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "a.jpg").write_text("x", encoding="utf-8")
        (root / "b.md").write_text("x", encoding="utf-8")
        (root / "c.py").write_text("x", encoding="utf-8")
        (root / "README").write_text("x", encoding="utf-8")
        (root / "folder").mkdir()
        (root / "folder" / "keep.txt").write_text("x", encoding="utf-8")

        assert classify("a.JPG") == "images", "大小写要统一"
        assert classify("README") == "others"
        assert classify("x.unknown") == "others"

        moves = plan_moves(root)
        names = {src.name for src, _ in moves}
        assert names == {"a.jpg", "b.md", "c.py", "README"}, f"计划不对: {names}"

        n = apply_moves(moves, dry_run=True)
        assert n == 0 and (root / "a.jpg").exists(), "dry_run 不能动文件"

        n = apply_moves(moves, dry_run=False)
        assert n == 4
        assert (root / "images" / "a.jpg").exists()
        assert (root / "docs" / "b.md").exists()
        assert (root / "code" / "c.py").exists()
        assert (root / "others" / "README").exists()
        assert (root / "folder" / "keep.txt").exists(), "子目录不能被处理"

        s = stats(root)
        assert s == {}, f"第一层已经没有文件了: {s}"

    print("== day20 全部通过 ==")
    print("=== 收工：git add . && git commit -m 'day20: 文件整理器 v1' ===")
