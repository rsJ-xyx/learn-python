# learn-python-2026

从零学 Python 到做出第一个 AI Agent 的学习仓库。

这个仓库只做一件事：**每天留下一次提交**。代码可以不漂亮，但必须每天有痕迹。

## 进度

| 周 | 主题 | 状态 |
| --- | --- |  |
| W1 | Python 语法最小集 | 已完成 |
| W2 | 用 Python 重写数据结构 | 已完成 |
| W3 | 面向对象 + 标准库 | 已完成 |
| W4 | Git 与工程习惯 | 进行中 |
| W5 | 第一次调用大模型 API | 未开始 |
| W6 | 异步与健壮性 | 未开始 |
| W7 | 手写 Function Calling | 未开始 |
| W8 | 收尾与表达 | 未开始 |

## 目录

| 文件 | 内容 |
| --- | --- |
| `day01.py` | 变量、类型与 10 道字符串练习 |
| `day02.py` | list / dict / set 的增删改查 |
| `day03.py` | 分支与循环（乘法表、素数、金字塔、FizzBuzz） |
| `day04.py` | 函数、参数、返回值、递归 |
| `day05.py` | 综合练习：文本词频统计（读文件 → 清洗 → 统计 → 输出） |
| `day06.py` | 第一周闭卷周测 |
| `day07.py` | 复盘日：修 bug、整理踩坑清单 |
| `day08.py` | 类与单链表（append / insert / delete / reverse） |
| `day09.py` | 栈与队列（括号匹配、两个栈实现队列、链表队列） |
| `day10.py` | 手写哈希表（哈希函数、链地址法、扩容） |
| `day11.py` | 二叉树（建树、三种遍历递归 + 迭代、BST 判断） |
| `day12.py` | 三种排序（插入 / 归并 / 快排）+ 复杂度实测 |
| `day13.py` | JSON 持久化 + 异常处理 + 命令行通讯录 |
| `day14.py` | W2 复盘日：补测试、填复杂度表 |
| `day15.py` | 面向对象进阶（继承、魔术方法、属性、dataclass） |
| `day16.py` | pathlib 文件操作（遍历、统计、dry-run 改名与归类） |
| `day17.py` | datetime + JSON 记账本数据层 |
| `day18.py` | argparse + logging：命令行记账本 |
| `day19.py` | 异常体系、上下文管理器、unittest、环境变量配置 |
| `day20.py` | 综合项目：文件整理器 v1（含 --apply 与日志） |
| `day21.py` | W3 复盘日 |
| `data_structures.py` | 自己实现的数据结构模块（链表、栈、队列、哈希表、树） |
| `sample.txt` | day05 / day06 用的测试文本 |

## 运行

在仓库根目录（`learn-python-2026`）下运行。各天的练习都可以直接执行：

```bash
python week01/day01.py
python week03/day19.py
python week04/day24.py
```

day20 的文件整理器（默认 dry-run，只显示计划；加 `--apply` 才真正移动文件）：

```bash
python week03/day20.py organize "C:\Users\alin\Downloads"          # 只看计划
python week03/day20.py organize "C:\Users\alin\Downloads" --apply  # 真正整理
python week03/day20.py stats "C:\Users\alin\Downloads"             # 统计各后缀数量
python week03/day20.py -v organize "C:\Users\alin\Downloads"       # 打开 DEBUG 日志（-v 放在子命令前）
```

日志默认写到当前目录的 `cleaner.log`（已被 `.gitignore` 忽略）。

### 示例输出

运行 `stats` 统计 Downloads 目录：

```bash
python week03/day20.py stats "C:\Users\alin\Downloads"
```

```text
{'.cpp': 1}
```

### 运行截图

![运行截图](docs/screenshot.png)

## 日志

- 2026-11-11 建仓，开始 W1
- w2 完成 2026-12-14
- 更新仓库目录 2026-12-15
- w3 完成 2026-12-24 弄清了文件储存路径和path对象，以及命令行的基本操作
