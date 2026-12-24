# day27.py —— W4 / D6
# 主题：pytest + 把 W2–W3 代码整理进仓库
#
# 今天分两半：
#
# A. 给下面的模块写 5 个 pytest 测试
#    1) 先安装 pytest（只需要装一次）：
#         python -m pip install pytest
#    2) 打开 week04/test_day27.py，把 5 个 TODO 测试补全
#    3) 运行：
#         python -m pytest week04/test_day27.py -v
#    期望：5 passed
#
# B. 整理清单（在终端做，做完在 [ ] 里打 x）：
#    [ ] git status 确认没有忘记提交的文件
#    [ ] README 目录和运行说明再核对一遍
#    [ ] .gitignore 是否忽略了日志 / 缓存 / 敏感文件
#    [ ] git log --oneline 回顾 W2–W3 的提交
#
# 每日一题：LeetCode 125 验证回文串（字符串）
#
#   python day27.py          # 跑模块自测（不需要 pytest）
#   python -m pytest week04/test_day27.py -v

import json
from pathlib import Path


def parse_amount(text):
    """把金额字符串转成 float，并四舍五入到两位小数。

    非数字、空串或金额 <= 0 时抛 ValueError。
    """
    try:
        value = float(text)
    except (TypeError, ValueError) as e:
        raise ValueError("金额必须是数字") from e
    if value <= 0:
        raise ValueError("金额必须大于 0")
    return round(value, 2)


def load_records(path):
    """读取 JSON 记录列表。

    - 文件不存在返回 []
    - JSON 损坏或顶层不是 list：抛 ValueError
    """
    p = Path(path)
    if not p.exists():
        return []
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ValueError("JSON 格式不合法") from e
    if not isinstance(data, list):
        raise ValueError("记录必须是列表")
    return data


def summarize(records):
    """按 category 汇总 amount，返回 {分类: 总金额}，金额保留两位小数。"""
    totals = {}
    for record in records:
        category = record.get("category", "unknown")
        totals[category] = totals.get(category, 0) + float(record.get("amount", 0))
    return {k: round(v, 2) for k, v in totals.items()}


# ================================================================ 自测
if __name__ == "__main__":
    import tempfile

    assert parse_amount("12.346") == 12.35
    for bad in ("abc", "", "-1", "0"):
        try:
            parse_amount(bad)
            raise AssertionError(f"应抛 ValueError: {bad!r}")
        except ValueError:
            pass

    assert summarize(
        [
            {"category": "food", "amount": 12.5},
            {"category": "food", "amount": 7.5},
            {"category": "transport", "amount": 5},
        ]
    ) == {"food": 20.0, "transport": 5.0}

    with tempfile.TemporaryDirectory() as d:
        missing = Path(d) / "missing.json"
        assert load_records(missing) == []

        good = Path(d) / "good.json"
        good.write_text(
            json.dumps([{"category": "food", "amount": 1}]), encoding="utf-8"
        )
        assert load_records(good) == [{"category": "food", "amount": 1}]

        bad_json = Path(d) / "bad.json"
        bad_json.write_text("{oops", encoding="utf-8")
        try:
            load_records(bad_json)
            raise AssertionError("坏 JSON 应抛 ValueError")
        except ValueError as e:
            assert e.__cause__ is not None

        not_list = Path(d) / "not_list.json"
        not_list.write_text('{"a": 1}', encoding="utf-8")
        try:
            load_records(not_list)
            raise AssertionError("不是 list 应抛 ValueError")
        except ValueError:
            pass

    print("== day27 模块自测通过 ==")
    print("=== 别忘了：补全 week04/test_day27.py 并运行 pytest ===")
