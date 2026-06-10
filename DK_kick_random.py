import random

def has_consecutive_three(pos_list):
    """检查列表中是否存在至少3个连续整数"""
    if len(pos_list) < 3:
        return False
    sorted_pos = sorted(pos_list)
    count = 1
    for i in range(1, len(sorted_pos)):
        if sorted_pos[i] == sorted_pos[i-1] + 1:
            count += 1
            if count >= 3:
                return True
        else:
            count = 1
    return False

def generate_valid_kick_positions(num=4):
    """生成无连续三个及以上位置的底鼓位置码"""
    while True:
        pos = sorted(random.sample(range(1, 17), num))
        if not has_consecutive_three(pos):
            return pos

def display_pattern_compact(kick_pos):
    hh = ''.join('x' if i % 2 == 1 else '.' for i in range(1, 17))
    snare = ''.join('o' if i in (5, 13) else '.' for i in range(1, 17))
    kick = ''.join('o' if i in kick_pos else '.' for i in range(1, 17))
    ruler_simple = '■___□___■___□___'
    print(f"底鼓位置: {kick_pos}")
    print(ruler_simple)
    print("=" * 16)
    print(hh)
    print(snare)
    print(kick)
    print("=" * 16)

def main():
    print("底鼓移位随机 (16分音符，一小节16个位置，底鼓4下)")
    print("自动避免三个及以上连续底鼓位置")
    print("按 Enter 生成新小节，q 退出\n")

    while True:
        kick_pos = generate_valid_kick_positions(4)
        display_pattern_compact(kick_pos)
        cmd = input("\n下一组 (回车 / q退出): ").strip().lower()
        if cmd == 'q':
            break

if __name__ == "__main__":
    main()