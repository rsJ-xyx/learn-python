# day22.py —— W4 / D1
# 主题：Git 基础 —— init / add / commit / log / diff
#
# 前三周你在"写代码"，这周开始练"管代码"。
# 先记住三个区域：
#   工作区（working tree） --git add--> 暂存区（staging area） --git commit--> 仓库（repository）
#
# 今日任务（在终端做，做完在 [ ] 里打 x）：
#   [ x] git status                 看哪些文件改了、哪些已暂存
#   [ x] git diff                   看工作区 vs 暂存区
#   [ x] 改一行代码（比如加一条注释），再看 git diff
#   [ x] git add week04/day22.py    把文件放进暂存区
#   [ x] git diff --staged          看暂存区 vs 最近一次提交
#   [ x] git commit -m "w4 d1: git 基础"
#   [ x] git log --oneline -5       看提交历史
#   [ x] 思考：为什么要有暂存区？直接提交不行吗？
#
# 每日一题：LeetCode 26 删除有序数组中的重复项（数组）
#LC26 已过 掌握双指针空间O（1），节约空间
#
#   python day22.py

# ---------------------------------------------------------------- Q1
# 解析 `git log --oneline` 的一行，例如：
#   "8a62375 chore: 忽略 scripts 目录"
# 返回 (hash, message) 的元组；
# 没有空格，或 hash / message 为空时抛 ValueError。
def split_oneline(line):
    log_hash,sep,message = line.partition(" ")
    message = message.strip()
    if not log_hash or not message:
        raise ValueError

    return log_hash,message


# ---------------------------------------------------------------- Q2
# is_clean(porcelain)：传入 `git status --porcelain` 的输出字符串。
# 没有任何改动（空串或只有空白）返回 True，否则返回 False。
def is_clean(porcelain):
    return porcelain.strip() == ""


# ---------------------------------------------------------------- Q3（思考题，只写注释）
# 用自己的话写：工作区、暂存区、仓库各放什么？为什么需要暂存区？
"""
工作区（working tree）：你磁盘上当前能编辑的所有文件内容（包括未跟踪文件）。
暂存区（staging area/index）：下一次提交的候选快照，由 git add 决定。
仓库（repository）：已经 commit 的提交历史，每次提交保存一份完整快照，之后一般不会被修改。
下一次 commit 要包含哪些改动”的缓冲/选择区。通过 git add 挑选文件或代码块，用 git diff --staged 检查即将提交的内容，再 git commit。它让你能把一次工作拆成多个清晰提交（比如先提交功能 A，再提交功能 B），而不是把工作区当前所有内容糊成一个大提交。
"""


# ================================================================ 自测
if __name__ == "__main__":
    assert split_oneline("8a62375 chore: 忽略 scripts 目录") == (
        "8a62375",
        "chore: 忽略 scripts 目录",
    )
    for bad in ("", "abc1234", "  chore: msg", "abc "):
        try:
            split_oneline(bad)
            raise AssertionError(f"应抛 ValueError: {bad!r}")
        except ValueError:
            pass

    assert is_clean("") is True
    assert is_clean("  \n") is True
    assert is_clean(" M week03/day19.py\n") is False
    assert is_clean("?? new.txt") is False

    print("== day22 全部通过 ==")
    print("=== 收工：git add week04/day22.py && git commit -m 'w4 d1: git 基础' ===")
