import random

# 单重音编码映射：8->1000, 4->0100, 2->0010, 1->0001
SINGLE_MAP = {
    '8': '1000',
    '4': '0100',
    '2': '0010',
    '1': '0001'
}
SINGLE_POOL = list(SINGLE_MAP.keys())

# 双重音编码映射（二进制4位）
DOUBLE_MAP = {
    'c': '1100',
    'a': '1010',
    '9': '1001',
    '6': '0110',
    '5': '0101',
    '3': '0011',
    '8': '1000',
    '4': '0100',
    '2': '0010',
    '1': '0001'
}
DOUBLE_POOL = list(DOUBLE_MAP.keys())

def pattern_to_notes(binary_pattern, start_hand='R'):
    """
    将二进制字符串（如'1000'）转换为重轻音序列，左右交替。
    '1'=重音(大写), '0'=轻音(小写)
    start_hand: 'R' 或 'L'，表示第一个音符用哪只手
    返回字符串，如 'Rlrl'
    """
    hands = ['R', 'L'] if start_hand == 'R' else ['L', 'R']
    result = []
    for i, bit in enumerate(binary_pattern):
        hand = hands[i % 2]
        if bit == '1':
            result.append(hand.upper())  # 重音大写
        else:
            result.append(hand.lower())  # 轻音小写
    return ''.join(result)

def generate_random_pattern(mode):
    """生成6拍的序列，返回 (codes_list, notes_lines)"""
    if mode == 'single':
        pool = SINGLE_POOL
        mapping = SINGLE_MAP
    else:  # double
        pool = DOUBLE_POOL
        mapping = DOUBLE_MAP

    codes = random.choices(pool, k=6)
    # 确定每拍的起始手：第一拍右手，之后交替？实际上每拍内左右独立交替，但拍间应连续。
    # 我们按全局连续交替：第一拍第一个音符右手，第二拍第一个音符应该是左手（因为上一拍结束在第四个音符，若4个音符则奇偶确定）
    # 更准确：每拍4个音符，连续24个音符，手顺序固定 R L R L ... 按位置索引。
    # 所以构建完整序列后分拍显示。
    full_sequence = []
    for code in codes:
        binary = mapping[code]
        # 暂时不指定起始手，先收集二进制位，最后统一分配手
        full_sequence.extend(list(binary))
    # 现在 full_sequence 是24个字符的列表，每个是'0'或'1'
    # 分配手：第0个位置右手，第1左手，交替
    notes = []
    for idx, bit in enumerate(full_sequence):
        hand = 'R' if idx % 2 == 0 else 'L'
        if bit == '1':
            notes.append(hand.upper())
        else:
            notes.append(hand.lower())
    # 分成6拍，每拍4个字符
    lines = []
    for i in range(6):
        beat_notes = ''.join(notes[i*4:(i+1)*4])
        lines.append(beat_notes)
    return codes, lines

def display_pattern(mode):
    codes, lines = generate_random_pattern(mode)
    # 输出编码序列
    print(f"\n编码序列: {' '.join(codes)}")
    print(f"哑鼓谱 (每拍4个16分音符，共6拍):")
    # 打印手标注行
    hand_line = ' '.join(lines)
    print(hand_line)
    # 生成动态符号行：大写→0，小写→o
    dynamic_line = []
    for ch in hand_line:
        if ch == ' ':
            dynamic_line.append(' ')   # 保持拍间空格
        elif ch.isupper():
            dynamic_line.append('0')
        else:  # 小写字母
            dynamic_line.append('o')
    print(''.join(dynamic_line))
    # 速度提示
    if mode == 'single':
        print("速度建议: 60 (每拍4个16分音符)")
    else:
        print("速度建议: 60 (每拍4个16分音符，双重音)")
    print("-" * 30)

def main():
    print("重音移位随机训练")
    print("1 - 单重音 (每拍一个重音，编码8421)")
    print("2 - 双重音 (每拍两个重音，编码ca96538421)")
    print("q - 退出")

    while True:
        choice = input("\n请选择 (1/2/q): ").strip().lower()
        if choice == 'q':
            break
        elif choice == '1':
            display_pattern('single')
        elif choice == '2':
            display_pattern('double')
        else:
            print("无效输入，请输入1、2或q")

if __name__ == "__main__":
    main()