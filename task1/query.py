"""交互查询部分：指定点的函数值、闭区间上的最值。"""


def show_function_values(a: int, b: int, c: int, x: float) -> None:
    y = a * x ** 2 + b * x + c
    print(f"f({x:g}) = {y:.4f}")


def show_interval_extremes(a: int, b: int, c: int,
                           vertex_x: float, vertex_y: float) -> None:
    left = float(input("请输入区间左端点："))
    right = float(input("请输入区间右端点："))

    if left > right:
        left, right = right, left

    y_left = a * left ** 2 + b * left + c
    y_right = a * right ** 2 + b * right + c

    values = [y_left, y_right]

    if left <= vertex_x <= right:
        values.append(vertex_y)

    print(f"区间：[{left}, {right}]")
    print(f"最大值：{max(values):.2f}")
    print(f"最小值：{min(values):.2f}")
