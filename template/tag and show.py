# tap.py
import sys, time

def getch():
    if sys.platform.startswith("win"):
        import msvcrt
        ch = msvcrt.getch()
        if ch in (b"\x00", b"\xe0"):
            ch += msvcrt.getch()
        return ch.decode("latin-1", "ignore")
    else:
        import termios, tty
        fd = sys.stdin.fileno()
        old = termios.tcgetattr(fd)
        try:
            tty.setcbreak(fd)
            ch = sys.stdin.read(1)
            if ch == "\x1b":
                ch += sys.stdin.read(2)
            return ch
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)


def main():
    stamps = []
    start = None

    print("回车 = 打一个时间点（第一次回车即起跑）")
    print("退格 = 撤销上一点     q = 结束\n")

    while True:
        key = getch()

        if key in ("\r", "\n"):
            if start is None:
                start = time.time()
                stamps.append(0.0)
                print("  ▶ 起跑  [0.000]")
            else:
                t = time.time() - start
                stamps.append(t)
                print(f"  #{len(stamps)-1:<2} {t:8.3f} s")

        elif key in ("\x7f", "\x08"):
            if len(stamps) > 1:
                old = stamps.pop()
                print(f"  ↩ 撤销 {old:.3f} s（剩 {len(stamps)} 点）")
            elif stamps:
                print("  （起跑点不能撤）")
            else:
                print("  （还没有点）")

        elif key == "q":
            break

    print("\n" + "=" * 30)
    print("TIMES = [" + ", ".join(f"{t:.3f}" for t in stamps) + "]")
    if stamps:
        print(f"# 共 {len(stamps)} 点，总长 {stamps[-1]:.3f} 秒")


if __name__ == "__main__":
    main()
    
    
    
    
    # show.py
import os, time

os.system("")          # 激活 Windows 终端 ANSI 颜色

start = time.time()

R = "\033[91m"; G = "\033[92m"; Y = "\033[93m"
B = "\033[94m"; P = "\033[95m"; C = "\033[96m"
X = "\033[0m"


def say(t, text, color):
    """等到 t 秒，整句一次打出，带颜色"""
    wait = t - (time.time() - start)
    if wait > 0:
        time.sleep(wait)
    print(color + text + X)


say(0.000, "故事的小黄花", R)
say(2.531, "从出生那年就飘着", Y)
say(5.118, "童年的荡秋千", G)
say(7.492, "随记忆一直晃到现在", C)
