# 实验一========== (1) reduce + lambda 求多个集合的并集 ==========
from functools import reduce

# 输入示例：可以输入类似 [{1,2,3},{3,4,5}]
set_list = eval(input("请输入包含若干集合的列表："))
result = reduce(lambda a, b: a | b, set_list)
print("多个集合的并集：", result)


# 实验二========== (2) 等比数列前n项和，使用 int() ==========
a1 = int(input("输入首项："))
q = int(input("输入公比（不等于1，小于36的正整数）："))
n = int(input("输入自然数n："))
sum_val = a1 * (q ** n - 1) / (q - 1)
print(f"等比数列前{n}项和：{sum_val}")


# 实验三========== (3) 字典统计，出现次数最多的字符 ==========
s = input("请输入字符串：")
count_dict = {}
for ch in s:
    count_dict[ch] = count_dict.get(ch, 0) + 1
max_char = max(count_dict, key=count_dict.get)
max_count = count_dict[max_char]
print(f"出现最多的字符：{max_char}，出现次数：{max_count}")


# 实验四========== (4) 统计字母和数字频次，字典保存输出 ==========
text = input("输入任意长字符串：")
freq_dict = {}
for c in text:
    if c.isalnum():
        freq_dict[c] = freq_dict.get(c, 0) + 1
print("字母和数字的频数字典：", freq_dict)