# day28.py —— W4 / D7
# 主题：W4 复盘 + ★ 关卡一（100 行独立小程序）
#
# 关卡一要求：不查 AI、不抄代码，独立写出 100 行左右的程序：
#   - 至少 3 个函数
#   - 用 JSON 读写文件
#   - 有异常处理
#   - 能跑通下面的自测
#
# 题目：命令行待办清单（JSON 持久化）
#   数据文件：环境变量 TODO_FILE，默认 "todos.json"
#   子命令：
#     python day28.py add "买牛奶"     添加待办
#     python day28.py list             列出待办
#     python day28.py done 1           把 id=1 标记为完成
#   数据格式：
#     [{"id": 1, "title": "买牛奶", "done": false}, ...]
#
# 今日任务（做完在 [ ] 里打 x）：
#   [ ] 先读完函数签名和自测，理解每个函数的行为
#   [ ] 关掉 AI，独立实现下面的 TODO
#   [ ] python week04/day28.py 全部通过
#   [ ] 提交：git add week04/day28.py && git commit -m "w4 d7: 关卡一待办清单"
#   [ ] 对照 W4 复盘：这周最难的 3 个点写进 Q2
#
# 每日一题：从本周做过的题里挑一道重做，或自选一道简单题
#
#   python day28.py

import argparse
import json
import os
import sys
from pathlib import Path


class TodoError(Exception):
    """待办清单相关错误的根异常。"""


# ---------------------------------------------------------------- Q1
# 补齐下面这些函数，让自测通过（可以加辅助函数，但不要改自测）。
def get_data_file():
    """返回数据文件路径：优先 TODO_FILE 环境变量，否则默认 "todos.json"。"""
    raise NotImplementedError


def load_tasks(path):
    """读取待办列表。

    - 文件不存在 -> 返回 []
    - JSON 损坏或顶层不是 list -> 抛 TodoError，并用 from e 保留原因
    """
    raise NotImplementedError


def save_tasks(tasks, path):
    """把列表写入 JSON 文件：ensure_ascii=False、indent=2、末尾换行。"""
    raise NotImplementedError


def add_task(tasks, title):
    """新建待办并 append 到 tasks，返回新记录。

    - title.strip() 为空 -> 抛 ValueError
    - id = 现有最大 id + 1（空列表从 1 开始）
    - 记录格式：{"id": id, "title": title.strip(), "done": False}
    """
    raise NotImplementedError


def complete_task(tasks, task_id):
    """把 id 对应的待办标记为 done=True 并返回它；找不到抛 TodoError。"""
    raise NotImplementedError


def build_parser():
    """argparse：add <title> / list / done <id>。"""
    raise NotImplementedError


def main(argv=None):
    """命令行入口：分发子命令并返回退出码（成功 0，参数/数据错误 1）。"""
    raise NotImplementedError


# ---------------------------------------------------------------- Q2（复盘，只写注释）
# 写 3 条这周最深的坑（现象 + 原因 + 避免），以及关卡一里卡住超过 30 分钟的地方：
# TODO


# ================================================================ 自测
if __name__ == "__main__":
    if len(sys.argv) > 1:
        raise SystemExit(main())

    import tempfile

    old = os.environ.pop("TODO_FILE", None)
    try:
        assert get_data_file() == Path("todos.json")
        os.environ["TODO_FILE"] = "custom.json"
        assert get_data_file() == Path("custom.json")
    finally:
        if old is None:
            os.environ.pop("TODO_FILE", None)
        else:
            os.environ["TODO_FILE"] = old

    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / "todos.json"
        tasks = load_tasks(path)
        assert tasks == []

        t1 = add_task(tasks, "买牛奶")
        t2 = add_task(tasks, "写作业")
        assert t1 == {"id": 1, "title": "买牛奶", "done": False}
        assert t2["id"] == 2

        try:
            add_task(tasks, "   ")
            raise AssertionError("空标题应抛 ValueError")
        except ValueError:
            pass

        save_tasks(tasks, path)
        loaded = load_tasks(path)
        assert loaded == tasks

        done = complete_task(loaded, 1)
        assert done["done"] is True
        assert loaded[1]["done"] is False

        try:
            complete_task(loaded, 999)
            raise AssertionError("不存在的 id 应抛 TodoError")
        except TodoError:
            pass

        path.write_text("{这不是 JSON", encoding="utf-8")
        try:
            load_tasks(path)
            raise AssertionError("坏 JSON 应抛 TodoError")
        except TodoError as e:
            assert e.__cause__ is not None, "要保留原始异常"

    print("== day28 关卡一自测通过 ==")
    print("=== 收工：git add week04/day28.py && git commit -m 'w4 d7: 关卡一' ===")
