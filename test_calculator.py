"""calculator.py 的单元测试。用 Python 标准库 unittest，零依赖。

运行命令：
    python -m unittest -v

当前应该看到 3 个测试全部失败 —— 这正是我们要让 AI 修的 bug。
"""

import unittest
from calculator import calculate_total, apply_coupon, average_price


class TestCalculator(unittest.TestCase):

    def test_discount(self):
        # 300 元打 9 折 = 270 元
        self.assertEqual(calculate_total([100, 200], discount=0.1), 270.0)

    def test_coupon_boundary(self):
        # 刚好满 100，应该减 20 = 80 元
        self.assertEqual(apply_coupon(100, threshold=100, off=20), 80)

    def test_average_empty(self):
        # 空列表求均价应返回 0，而不是崩溃
        self.assertEqual(average_price([]), 0)


if __name__ == "__main__":
    unittest.main()
