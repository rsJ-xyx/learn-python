# day26.py —— W4 / D5
# 主题：代码风格 —— 命名、函数拆分、docstring
#
# 今日任务（做完在 [ ] 里打 x）：
#   [x ] 读下面的 process_orders，先运行自测看当前行为
#   [x ] 把它拆成多个小函数（比如算行小计、算折扣、算税）
#   [x ] 给 process_orders 和每个新函数写 docstring
#   [x ] 消除魔法数字：0.13 的税率要能看懂
#   [x ] 行为和原来完全一致，自测必须仍然通过
#   [x ] 写一句：你用了哪些命名规则？
#
# 提醒：函数应该只做一件事；名字要说"做什么"，不是"怎么做"。
#
# 每日一题：LeetCode 14 最长公共前缀（字符串）
# 横向扫描提前返回寻找最长公共前缀
#   python day26.py

# ---------------------------------------------------------------- Q1
# 这是一段"能跑但风格差"的代码：
#   - 一个函数干了 4 件事
#   - 变量名 o / item 含义模糊
#   - 0.13 魔法数字
#   - 没有 docstring
# 请重构它（可以拆函数、改局部变量名），但保持返回值不变。
TAX_RATE = 0.13
def calculate_total(orders):
    """
    计算商品总价
    """
    total = {}
    for order in orders:
        if not order.get("items"):
            continue
        for item in order["items"]:
            total[order["id"]] = total.get(order["id"], 0) + item["price"] * item["qty"]
    return total

def apply_discount(orders,total):
    """
    计算商品折后总价
    """
    discounted = {}
    for order in orders:
        if not order.get("items"):
            continue
        discount = order.get("discount", 0)
        discounted[order["id"]] = total[order["id"]]*(1-discount)
    return discounted

def add_tax(discounted,tax_rate = TAX_RATE,):
    """
    返回商品税后字典
    """
    return {
        order_id: round(value * (1+tax_rate),2)
        for order_id, value in discounted.items()
    }


def process_orders(orders):
    """
    总函数返回商品税后列表输出
    """
    total = calculate_total(orders)
    discounted = apply_discount(orders,total)
    totals = add_tax(discounted,TAX_RATE)
    return [{"id": order_id,"total": total} for order_id, total in totals.items()]


# ---------------------------------------------------------------- Q2（只写注释）
# 写 3 个你重构后的函数名，以及一句话说明每个函数只负责什么：
#calculate_total(orders)    计算商品总价
#apply_discounted(orders,total)    计算商品折后总价
#add_tax(discounted,tax_rate = TAX_RATE)   返回商品税后字典


# ================================================================ 自测
if __name__ == "__main__":
    sample = [
        {"id": 1, "items": [{"price": 100, "qty": 2}], "discount": 0.1},
        {"id": 2, "items": [{"price": 50, "qty": 1}]},
        {"id": 3, "items": []},
    ]
    assert process_orders(sample) == [
        {"id": 1, "total": 203.4},
        {"id": 2, "total": 56.5},
    ]
    assert process_orders([]) == []
    assert process_orders([{"id": 4, "items": []}]) == []
    assert process_orders.__doc__, "给 process_orders 写 docstring"

    print("== day26 全部通过 ==")
    print("=== 收工：git add week04/day26.py && git commit -m 'w4 d5: 代码风格' ===")
