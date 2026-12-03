"""购物车计价模块。

业务规则（写在这里，方便你对照）：
  1. calculate_total: 把商品价格加总，再打折扣。折扣 0.1 表示打 9 折（减 10%）。
  2. apply_coupon: 满减券，订单满 threshold 元减 off 元；不满则不减。
  3. average_price: 求商品均价；空列表返回 0。
"""


def calculate_total(prices, discount=0.0):
    """加总商品价格并打折。discount=0.1 表示打 9 折。"""
    subtotal = sum(prices)
    total = subtotal * (1 - discount)
    return round(total, 2)


def apply_coupon(total, threshold, off):
    """满 threshold 减 off；不满则不减。"""
    if total >= threshold:
        return total - off
    return total


def average_price(prices):
    """求均价；空列表返回 0。"""
    count = len(prices)
    if count == 0:
        return 0
    return sum(prices) / count


if __name__ == "__main__":
    print(calculate_total([100, 200], discount=0.1))  # 期望 270.0
    print(apply_coupon(100, 100, 20))                   # 期望 80
    print(average_price([]))                            # 期望 0
