# ========== 任务1：创建文本文件，写入多行，再读取输出 ==========
file_name = "test.txt"
# 写入
with open(file_name, "w", encoding="utf-8") as f:
    f.write("第一行内容\n")
    f.write("第二行内容\n")
    f.write("第三行内容\n")

# 读取输出
with open(file_name, "r", encoding="utf-8") as f:
    content = f.read()
print("===== 任务1 文件内容 =====")
print(content)


# ========== 任务2：统计行数、字符数、单词数 ==========
line_count = 0
char_count = 0
word_count = 0

with open(file_name, "r", encoding="utf-8") as f:
    for line in f:
        line_count += 1
        char_count += len(line)
        words = line.strip().split()
        word_count += len(words)

print("\n===== 任务2 统计结果 =====")
print(f"行数：{line_count}")
print(f"字符数（含换行）：{char_count}")
print(f"单词数（按空格分割）：{word_count}")


# ========== 任务3：追加用户输入到文件末尾 ==========
user_input = input("\n===== 任务3，请输入要追加的内容：")
with open(file_name, "a", encoding="utf-8") as f:
    f.write(user_input + "\n")

# 追加后查看
with open(file_name, "r", encoding="utf-8") as f:
    print("追加后的文件：")
    print(f.read())


# ========== 任务4：复制文件，并且对比源文件和目标文件 ==========
copy_name = "test_copy.txt"
# 复制
with open(file_name, "r", encoding="utf-8") as src, open(copy_name, "w", encoding="utf-8") as dst:
    dst.write(src.read())

# 对比内容
with open(file_name, "r", encoding="utf-8") as f1, open(copy_name, "r", encoding="utf-8") as f2:
    data1 = f1.read()
    data2 = f2.read()

print("\n===== 任务4 文件对比 =====")
if data1 == data2:
    print("源文件与复制文件内容一致")
else:
    print("源文件与复制文件内容不一致")


# ========== 任务5：上面全部已经使用 with 语句 ==========
# with 语句结束后会自动关闭文件，不需要手动 f.close()
print("\n===== 任务5 说明 =====")
print("本实验全部读写操作均使用 with，代码块结束自动关闭文件")
