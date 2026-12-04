# -*- coding: utf-8 -*-
import tracemalloc

def read_all(path):
    """一次性读：readlines 把全部行装进列表"""
    with open(path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    return sum(len(line) for line in lines)

def gen_lines(path):
    """生成器逐行读"""
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            yield line

def read_by_gen(path):
    total = 0
    for line in gen_lines(path):   # 必须完整迭代，生成器才真正干活
        total += len(line)
    return total

# 测 A：一次性读
tracemalloc.start()
total_a = read_all('big.txt')
_, peak_a = tracemalloc.get_traced_memory()
tracemalloc.stop()

# 测 B：生成器逐行
tracemalloc.start()
total_b = read_by_gen('big.txt')
_, peak_b = tracemalloc.get_traced_memory()
tracemalloc.stop()

print(f'A 一次性读: 峰值 {peak_a / 1024:.1f} KB, 总字符 {total_a}')
print(f'B 生成器读: 峰值 {peak_b / 1024:.1f} KB, 总字符 {total_b}')
print(f'内存差距: {peak_a / peak_b:.0f} 倍')
