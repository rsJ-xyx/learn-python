# day24.py —— W4 / D3
# 主题：推到 GitHub + 写 README（含截图与运行步骤）
#
# 今日任务（做完在 [ ] 里打 x）：
#   [x ] git remote -v                 确认 origin 指向你的 GitHub 仓库
#   [x ] git status                    确认工作区干净
#   [x ] git push                      把本地提交推上去
#   [x ] 打开 GitHub 网页，确认文件都在
#   [x ] README 补全：项目介绍 / 运行步骤 / 一张真实运行截图
#   [x ] 截图放 docs/screenshot.png，并在 README 里引用：
#       ![运行截图](docs/screenshot.png)
#   [x ] 本地运行：python week03/day20.py stats "C:\Users\alin\Downloads"
#       并把输出粘进 README（证明命令真能用）
#
# 每日一题：LeetCode 1 两数之和（哈希表）
# 时间复杂度O(n)降成O(1)
#
#   python day24.py

# ---------------------------------------------------------------- Q1
# render_table(rows, headers=("文件", "内容")) -> str
#   把 [(文件名, 说明), ...] 渲染成 Markdown 表格，例如：
#     | 文件 | 内容 |
#     | --- | --- |
#     | day20.py | 文件整理器 |
#   没有数据时只输出表头和分隔行。
# 提示：每行用 "| " + " | ".join(...) + " |" 拼
def render_table(rows, headers=("文件", "内容")):
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    if rows:
        for row in rows:
            lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)

# ---------------------------------------------------------------- Q2
# render_run_section(commands, title="运行") -> str
#   生成 README 里的"运行"小节（注意 bash 代码围栏是三个反引号）：
#
#     ## 运行
#
#     ```bash
#     python week01/day01.py
#     python week03/day20.py --help
#     ```
#
#   命令列表为空时也保留空的代码块。
def render_run_section(commands, title="运行"):
    body = "\n".join(commands)
    if body:
        body += "\n"
    return f"## {title}\n\n```bash\n{body}```\n"

# ---------------------------------------------------------------- Q3（思考题，只写注释）
# 如果你是第一次看到这个仓库的人：
#   1) 怎么知道它是干什么的？
#   2) 怎么在 1 分钟内跑起来？
#   3) 怎么知道它跑成功了？
# 把答案对应的 README 位置写下来（哪一节、写什么）。
"""
它是干什么的？→ README 的“项目介绍/简介”一节
1 分钟内怎么跑起来？→ “运行”一节
怎么知道跑成功了？→ 示例输出/截图
"""



# ================================================================ 自测
if __name__ == "__main__":
    rows = [("day20.py", "文件整理器"), ("README.md", "项目说明")]
    assert render_table(rows) == (
        "| 文件 | 内容 |\n"
        "| --- | --- |\n"
        "| day20.py | 文件整理器 |\n"
        "| README.md | 项目说明 |"
    )
    assert render_table([], headers=("A", "B")) == "| A | B |\n| --- | --- |"

    cmds = ["python week01/day01.py", "python week03/day20.py --help"]
    assert render_run_section(cmds) == (
        "## 运行\n\n"
        "```bash\n"
        "python week01/day01.py\n"
        "python week03/day20.py --help\n"
        "```\n"
    )
    assert render_run_section([], "安装") == "## 安装\n\n```bash\n```\n"

    print("== day24 全部通过 ==")
    print("=== 收工：git add week04/day24.py && git commit -m 'w4 d3: README 与推送' ===")
