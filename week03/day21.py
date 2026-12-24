# day21.py —— W3 / D7
# 主题：复盘日
#
# 这周的主题是"把代码变成工具"：类、路径、时间、命令行、日志、测试、配置。
# 今天不写新功能，只做四件事：自评、重写、写坑、更新 README。
#
#   python day21.py


# ---------------------------------------------------------------- Q1
# 这周的 7 个主题，各用一句话写下"我现在能干什么"（要求具体到动作）：
#   - 面向对象进阶
#   - pathlib
#   - datetime
#   - json 持久化
#   - argparse
#   - logging
#   - unittest
# 写不出来的那一项，就是你要补的。
#pathilb:利用Path创建对象存储路径，用path.iterdir()遍历一层目录，用path.rglob()递归遍历目录，is_file()判断是否是文件，exists()判断路径是否存在
#datetime:创建date对象，fromisoformat()转换字符串为date，strftime格式化date输出字符串，.days输出天数
#json持久化:dumps()把python对象转换成json字符串，dump()转换python对象为json文件，实现文件储存；load读取json文件为python对象，loads读取json字符串为python对象，实现文件读取
#argparse:argparse.ArgumentParser()创建解析器对象，add_argument()接受对象，parse_args()解析对象,add_subparsers()创建子对象
#logging:basicconfig()定义根logger规则，debug，info，warning，error确定日志不同等级，用-v控制输出
#unittest:继承unittest.TestCase类，函数必须以test_开头，可以用TestLoader包装，然后TextTestRunner().run()进行测试

# ---------------------------------------------------------------- Q2
# 重写本周最难的一段（大概率是 day20 的 main / apply_moves，或 day18 的 argparse 子命令）。
# 关掉原文件，从空白开始，20 分钟内看能不能写出来。
# 写不出来的部分记下来，那就是你还没真懂的地方。
#argparse命令
import argparse


def build_parser():
    parser = argparse.ArgumentParser(prog="测试",description="一次重写测试")
    parser.add_argument("-v","--verbose",action="store_true",help="输出日志调试")

    subparser = parser.add_subparsers(dest="command",required=True)

    p_add = subparser.add_parser("add",help="添加一条记录")
    p_add.add_argument("amount",type=float)
    p_add.add_argument("--category",type=str)
    p_add.add_argument("--date",default=None,type=str)
    p_add.add_argument("--note",type=str)
    p_add.add_argument("--file",default="ledger.json", type=str)

    p_list = subparser.add_parser("list",help="展示记录")
    p_list.add_argument("--file",default="ledger.json", type=str)

    p_sum = subparser.add_parser("sum",help="求和输出")
    p_sum.add_argument("--file",default="ledger.json", type=str)

    return parser


# ---------------------------------------------------------------- Q3
# 写 3 条"技术型"坑点，格式必须是三段：现象 + 原因 + 避免。
# 参考你这一周真实踩过的：
#   - 文件路径拼接用 "/" 导致跨平台出错
#   - 改名 / 移动文件时目标已存在 → 覆盖数据
#   - 日志级别设错，INFO 模式下 DEBUG 全丢
#   - 子命令忘了 required=True，parse_args([]) 不报错
"""
1.subparsers里没写required参数，不传子命令不报错   required要求必须传子命令，不写不传子命令也不报错    创建subparsers时默认添加required add_subparsers(dest="command",required=True)
2.修改文件路径时用了with_name()，查找文件时找不到   with_name()是获得新的path对象不修改硬盘文件位置    用rename才修改，正真修改文件位置时一律用rename
3.函数默认参数logger置空时函数调用logger报错  logger为None时不能调用，要不就用全局logging要不就用log = logger or logging.getLogger("__main__")处理不输入logger的默认情况  尽量用全局logging根logger，设置了局部logger后先处理默认情况
"""

# ---------------------------------------------------------------- Q4
# 更新 README：
#   ① 进度表把 W3 标成「已完成」
#   ② 目录表补上 day15–day21
#   ③ 日志里写一行这周的收获（不超过 30 字）
#   ④ 把 day20 的工具用法写进 README 的"运行"一节（它是你这个仓库第一个"产品"）



# ---------------------------------------------------------------- Q5
# 跑一遍 git log：
#   这一周应该有 7 条提交，每条都说清当天做了什么。
#   如果有哪一天没有提交，现在补一条（哪怕只是 "day17: 补注释"）。



# ---------------------------------------------------------------- Q6
# 下周预告：W4 是「Git 与工程习惯」，重点：
#   - 分支、合并、冲突处理（你已经在用 git 了，但只会 commit/push）
#   - pytest 测试框架（比 unittest 更简洁）
#   - .gitignore、README、commit 规范
#   - **从下周开始每天 1 道 LeetCode 简单题**（按标签：数组 → 哈希表 → 字符串）
#
# 写一句：你有没有一个"特别想现在就做"的小工具，能从下周开始做？
# 注意：W4 不强制做新项目，重点是把工程习惯补齐。
"""
好像没有。。。
"""

if __name__ == "__main__":
    print("自测")
    print(build_parser().parse_args(["add", "12.5", "--category", "food"]))

print("=== 收工：git add . && git commit -m 'day21: W3 复盘' ===")
