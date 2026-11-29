"""程序入口：负责整体流程调度。"""
from task1.input_helper import read_coefficients
from report import analyze
from query import show_function_values, show_interval_extremes


def main() -> None:
    print("一元二次函数 f(x) = ax^2 + bx + c 分析程序")
    a, b, c = read_coefficients()
    vertex_x, vertex_y = analyze(a, b, c)

    while True:
        cmd = input("\n输入数字求函数值 | r 求区间最值 | n 重新输入系数 | q 退出：").strip().lower()

        if cmd == "q":
            print("程序结束。")
            break
        elif cmd == "n":
            a, b, c = read_coefficients()
            vertex_x, vertex_y = analyze(a, b, c)
        elif cmd == "r":
            show_interval_extremes(a, b, c, vertex_x, vertex_y)
        else:
            try:
                x = float(cmd)
                show_function_values(a, b, c, x)
            except ValueError:
                print("看不懂这个输入，请输入数字、r、n 或 q。")


if __name__ == "__main__":
    main()
