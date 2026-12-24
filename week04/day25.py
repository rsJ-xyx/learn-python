# day25.py —— W4 / D4
# 主题：调试 —— 断点 / pdb / logging 定位一个真实 bug
#
# 今日任务（做完在 [ ] 里打 x）：
#   [ ] 先直接运行 python week04/day25.py，看哪个断言失败
#   [ ] 用 pdb 调试：
#         python -m pdb week04/day25.py
#         (pdb) b week04/day25.py:<出问题的行号>
#         (pdb) c           继续运行，停在断点
#         (pdb) n           执行下一行
#         (pdb) p total     打印变量
#         (pdb) p result
#         (pdb) q           退出
#   [ ] 找到 bug 后修复，再运行自测通过
#   [ ] 在下面的 Q2 里写清楚：bug 是什么？你是怎么用 pdb 看到的？
#   [ ] 想一下：什么时候该用 logging.debug 代替 print？
#
# 每日一题：LeetCode 242 有效的字母异位词（哈希表）
#
#   python day25.py

# ---------------------------------------------------------------- Q1
# 下面这个函数现在有 bug：自测会失败。
# 不要直接改断言，先用 pdb / logging 找到原因再修。
# 需求：按分类累加金额，返回 {分类: 总金额}。
#   [("food", 10), ("food", 5), ("transport", 3), ("transport", 7)]
#   -> {"food": 15, "transport": 10}
def group_sums(pairs):
    result = {}
    total = 0
    for category, amount in pairs:
        total += amount
        result[category] = total
    return result


# ---------------------------------------------------------------- Q2（只写注释）
# 现象：
# 原因：
# 你怎么用 pdb 看到的（写出你敲的命令和看到的变量值）：
# 避免方式 / 以后写循环时的注意点：
# TODO


# ================================================================ 自测
if __name__ == "__main__":
    assert group_sums(
        [("food", 10), ("food", 5), ("transport", 3), ("transport", 7)]
    ) == {"food": 15, "transport": 10}
    assert group_sums([]) == {}
    assert group_sums([("a", 1), ("b", 2), ("a", 3)]) == {"a": 4, "b": 2}

    print("== day25 全部通过 ==")
    print("=== 收工：git add week04/day25.py && git commit -m 'w4 d4: 调试' ===")
