import random

def generate_open_positions():
    """从[9,11,13,15]中随机选两个不同的开镲位置（网格坐标）"""
    candidates = [9, 11, 13, 15]
    return sorted(random.sample(candidates, 2))

def display_pattern_compact(open_positions):
    # HH行：16个字符，奇数位是击打点
    hh = []
    for i in range(1, 17):
        if i % 2 == 1:   # HH击打位
            if i in open_positions:
                hh.append('O')   # 开镲
            else:
                hh.append('x')   # 闭合HH
        else:
            hh.append('.')
    hh_str = ''.join(hh)

    # 军鼓行：二四拍正拍位置5和13
    snare = ''.join('o' if i in (5, 13) else '.' for i in range(1, 17))

    # 底鼓行：一三拍正拍位置1和9
    kick = ''.join('o' if i in (1, 9) else '.' for i in range(1, 17))

    # 标尺
    ruler = '■___□___■___□___'

    print(f"\n开镲位置 (网格坐标): {open_positions}")
    print(ruler)
    print("=" * 16)
    print(hh_str)
    print(snare)
    print(kick)
    print("=" * 16)

def main():
    print("3-4拍开镲随机训练（后两拍，每小节开镲两次）")
    print("右手8分HH：x闭合，O开镲；军鼓二四拍(o)；底鼓一三拍(o)")
    print("按 Enter 生成新开镲位置，q 退出\n")

    while True:
        open_positions = generate_open_positions()
        display_pattern_compact(open_positions)
        cmd = input("\n下一组 (回车 / q退出): ").strip().lower()
        if cmd == 'q':
            break

if __name__ == "__main__":
    main()