# day23.py —— W4 / D2
# 主题：分支、合并、冲突解决（故意制造一次冲突）
#
# 今日任务（在终端做，做完在 [ ] 里打 x）：
#   [ ] git switch -c practice/conflict      新建并切换到分支
#   [ ] 在 README.md（或任意文件）同一行改出 A 版本，提交
#   [ ] git switch main
#   [ ] 把同一行改成 B 版本，提交
#   [ ] git merge practice/conflict          触发冲突
#   [ ] 打开冲突文件，删掉 <<<<<<< / ======= / >>>>>>> 标记，保留想要的内容
#   [ ] git add <冲突文件> && git commit -m "解决冲突"
#   [ ] git log --oneline --graph --all      看分叉和合并
#   [ ] git branch -d practice/conflict      删掉练习分支
#
# 记住冲突标记长这样：
#   <<<<<<< HEAD
#   当前分支（main）的内容
#   =======
#   被合并分支的内容
#   >>>>>>> practice/conflict
#
# 每日一题：LeetCode 121 买卖股票的最佳时机（数组）
#
#   python day23.py

# ---------------------------------------------------------------- Q1
# has_conflict(text) -> bool：文本里是否包含冲突标记（<<<<<<< 开头的一行就够了）。
def has_conflict(text):
    return any(line.startswith("<<<<<<<") for line in text.splitlines())


# ---------------------------------------------------------------- Q2
# resolve(text, side="ours") -> str：
#   按行扫描文本，遇到冲突块：
#     <<<<<<< 之后、======= 之前是 ours 部分
#     ======= 之后、>>>>>>> 之前是 theirs 部分
#   根据 side 选 "ours" 或 "theirs"；side 只能是这两个值，否则抛 ValueError。
#   冲突标记行本身删掉，其他行原样保留；返回结果用 "\n" 连接，
#   并保持原文末尾是否带换行。
# 提示：先 splitlines() 扫，最后 "\n".join(lines) + ("\n" if 原文以换行结尾 else "")
def resolve(text, side="ours"):
    if side not in ["ours", "theirs"]:
        raise ValueError("side 只能是 'ours' 或 'theirs'")

    end_with_newline = text.endswith("\n")
    result = []
    ours = []
    theirs = []
    state = "normal"

    for line in text.splitlines():
        if line.startswith("<<<<<<<"):
            state = "ours"
            ours = []
            theirs = []
            continue

        if line.startswith("=======") and state == "ours":
            state = "theirs"
            continue

        if line.startswith(">>>>>>>") and state == "theirs":
            state = "normal"
            result.extend(ours if side == "ours" else theirs)
            continue

        if state == "normal":
            result.append(line)
        elif state == "theirs":
            theirs.append(line)
        else:
            ours.append(line)

    if state != "normal":
        raise ValueError("冲突块不完整")

    return "\n".join(result) + ("\n" if end_with_newline else "")

# ---------------------------------------------------------------- Q3（思考题，只写注释）
# 写一句：解决冲突时，你通常该问自己什么问题来选 ours / theirs？



# ================================================================ 自测
if __name__ == "__main__":
    sample = (
        "a\n"
        "<<<<<<< HEAD\n"
        "ours\n"
        "=======\n"
        "theirs\n"
        ">>>>>>> feature\n"
        "b\n"
    )
    assert has_conflict(sample) is True
    assert has_conflict("a\nb\n") is False

    assert resolve(sample, "ours") == "a\nours\nb\n"
    assert resolve(sample, "theirs") == "a\ntheirs\nb\n"
    assert resolve(sample) == "a\nours\nb\n", "默认 side 应为 ours"
    assert resolve("a\nb", "ours") == "a\nb", "没有冲突时原样返回"

    try:
        resolve(sample, "both")
        raise AssertionError("side 非法应抛 ValueError")
    except ValueError:
        pass

    print("== day23 全部通过 ==")
    print("you are ok")
    print("=== 收工：git add week04/day23.py && git commit -m 'w4 d2: 分支与冲突' ===")
