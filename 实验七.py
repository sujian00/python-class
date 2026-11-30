# 任务1：统计字符串长度、字母、数字、空格、其他字符
s = input("请输入原始字符串：")
length = len(s)
letter = 0
digit = 0
space = 0
other = 0
for c in s:
    if c.isalpha():
        letter += 1
    elif c.isdigit():
        digit += 1
    elif c.isspace():
        space += 1
    else:
        other += 1
print("=====任务1 字符统计=====")
print(f"总长度：{length}，字母：{letter}，数字：{digit}，空格：{space}，其他字符：{other}")

# 任务2：判断回文
clean_s = s.replace(" ", "")
print("\n=====任务2 回文判断=====")
if clean_s == clean_s[::-1]:
    print("该字符串是回文字符串")
else:
    print("该字符串不是回文字符串")

# 任务3：子串查找、替换、分割、连接
print("\n=====任务3 子串操作=====")
sub = input("请输入要查找的子串：")
pos = s.find(sub)
if pos != -1:
    print(f"子串首次出现位置：{pos}")
    new_sub = input("输入替换内容：")
    s_new = s.replace(sub, new_sub)
    print(f"替换后字符串：{s_new}")
    split_mark = input("输入分割符号：")
    parts = s_new.split(split_mark)
    print(f"分割结果：{parts}")
    join_mark = input("输入连接符：")
    join_str = join_mark.join(parts)
    print(f"重新连接后的字符串：{join_str}")
else:
    print("未找到该子串")

# 任务4：f-string格式化输出学生信息
print("\n=====任务4 学生信息表=====")
name = "李四"
stu_id = "20260101"
age = 19
score = 92.3
print(f"姓名：{name}\n学号：{stu_id}\n年龄：{age}\n分数：{score:.1f}")

# 任务5：凯撒加密解密
def caesar(text, offset):
    res = ""
    for c in text:
        if c.islower():
            res += chr((ord(c) - ord('a') + offset) % 26 + ord('a'))
        elif c.isupper():
            res += chr((ord(c) - ord('A') + offset) % 26 + ord('A'))
        else:
            res += c
    return res

print("\n=====任务5 凯撒加密解密=====")
msg = input("输入要处理的文本：")
k = int(input("偏移量（加密填3，解密填-3）："))
result = caesar(msg, k)
print(f"处理结果：{result}")