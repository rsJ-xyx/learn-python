"""day27 的 pytest 练习。

把下面 5 个 test_ 函数补全，然后运行：
    python -m pytest week04/test_day27.py -v

提示：
- 正常情况用 assert
- 预期抛异常用 pytest.raises(...)
- 需要临时文件就用 pytest 的 tmp_path fixture
"""
import pytest

try:
    from day27 import parse_amount, load_records, summarize
except ImportError:  # 从仓库根目录跑 pytest 时的兜底
    from week04.day27 import parse_amount, load_records, summarize


def test_parse_amount_ok():
    # TODO: 正常金额，例如 "12.5" -> 12.5；再测一个会四舍五入的值
    raise NotImplementedError


def test_parse_amount_rejects_invalid():
    # TODO: 用 pytest.raises(ValueError) 覆盖 "abc" 和 "-1"
    raise NotImplementedError


def test_load_records_missing_file(tmp_path):
    # TODO: 文件不存在时应返回 []
    raise NotImplementedError


def test_load_records_bad_json(tmp_path):
    # TODO: 写一个内容为 "{oops" 的文件，断言 load_records 抛 ValueError
    raise NotImplementedError


def test_summarize_by_category():
    # TODO: 构造几条记录，断言按 category 汇总的金额正确
    raise NotImplementedError
