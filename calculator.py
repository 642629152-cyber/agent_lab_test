"""一个故意留有 bug 的购物车计价模块 —— 用来体验 AI 编程智能体如何修 bug。

业务规则（写在这里，方便你对照）：
  1. calculate_total: 把商品价格加总，再打折扣。折扣 0.1 表示打 9 折（减 10%）。
  2. apply_coupon: 满减券，订单满 threshold 元减 off 元；不满则不减。
  3. average_price: 求商品均价；空列表返回 0。

这个文件里埋了 3 个 bug，测试会失败。任务就是让 AI 把它们找出来并修好。
"""


def calculate_total(prices, discount=0.0):
    """加总商品价格并打折。discount=0.1 表示打 9 折。"""
    subtotal = sum(prices)
    # BUG 1: 打折应该是乘以 (1 - discount)，这里写成了 (1 + discount)，越打越贵
    total = subtotal * (1 + discount)
    return round(total, 2)


def apply_coupon(total, threshold, off):
    """满 threshold 减 off；不满则不减。"""
    # BUG 2: 应该用 >= 判断，这里写成了 >，导致刚好满额时不减
    if total > threshold:
        return total - off
    return total


def average_price(prices):
    """求均价；空列表返回 0。"""
    # BUG 3: 没有处理空列表，prices 为空时会除以 0 抛异常
    return sum(prices) / len(prices)


if __name__ == "__main__":
    print(calculate_total([100, 200], discount=0.1))  # 期望 270.0
    print(apply_coupon(100, 100, 20))                   # 期望 80
    print(average_price([]))                            # 期望 0
