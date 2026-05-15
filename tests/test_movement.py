import math
from movement import position_on_circle


def test_circle_point():
    x, y = position_on_circle(0, 0, 1, 0)
    assert abs(x - 1) < 1e-6 and abs(y) < 1e-6
