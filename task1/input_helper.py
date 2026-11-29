"""负责所有用户输入的读取。"""


def read_coefficients() -> tuple[int, int, int]:
    a = int(input("输入 a: "))
    b = int(input("输入 b: "))
    c = int(input("输入 c: "))
    return a, b, c
