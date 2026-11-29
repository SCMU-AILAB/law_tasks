"""数学分析部分：判别式、实数根、顶点与开口方向。"""
from math import sqrt


def calc_discriminant(a: int, b: int, c: int) -> float:
    return b * b - 4 * a * c


def show_roots(a: int, b: int, c: int, delta: float) -> None:
    if delta > 0:
        x1 = (-b + sqrt(delta)) / (2 * a)
        x2 = (-b - sqrt(delta)) / (2 * a)
        print("方程有两个实数根：")
        print(f"   x1 = {x1:.2f}")
        print(f"   x2 = {x2:.2f}")
    elif delta == 0:
        x = -b / (2 * a)
        print("方程有一个实数根：")
        print(f"   x = {x:.2f}")
    else:
        print("Delta < 0，方程无实数根")


def show_vertex(a: int, b: int, c: int) -> tuple[float, float]:
    vertex_x = -b / (2 * a)
    vertex_y = a * vertex_x ** 2 + b * vertex_x + c

    print(f"顶点坐标：({vertex_x:.2f}, {vertex_y:.2f})")
    print(f"对称轴：x = {vertex_x:.2f}")

    if a > 0:
        print("抛物线开口向上")
    else:
        print("抛物线开口向下")

    return vertex_x, vertex_y


def analyze(a: int, b: int, c: int) -> tuple[float, float]:
    """一次性输出完整分析报告，返回顶点坐标供后续查询使用。"""
    print(f"\n当前函数：f(x) = {a}x^2 + {b}x + {c}")

    delta = calc_discriminant(a, b, c)
    print(f"判别式 Delta = {delta}")

    show_roots(a, b, c, delta)
    vertex_x, vertex_y = show_vertex(a, b, c)
    return vertex_x, vertex_y
