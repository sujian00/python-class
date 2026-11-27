import random
print("*********任务一*********")
answer = random.randint(1, 100)
max_times =5
for i in range(max_times):
    guess = int(input(f"请猜一个1~100的数字，剩余机会{max_times-i}次"))
    if guess == answer:
        print("猜对了！")
        break
    elif guess > answer:
        print("猜大了")
    else:
        print("猜小了")
else:
    print(f"次数用完，游戏结束，正确答案是:{answer}")

print("**************任务二**************")
# 任务2 成绩统计 另一种写法
you = liang = zhong = jige = bujige = 0
count = 0

print("\n===== 成绩统计 =====")
while True:
    score = int(input("请输入成绩（输入-1结束）："))
    if score == -1 or count == 10:
        break
    if not (0 <= score <= 100):
        print("成绩无效，请重新输入！")
        continue

    count += 1
    if score >= 90:
        level = "优"
    elif score >= 80:
        level = "良"
    elif score >= 70:
        level = "中"
    elif score >= 60:
        level = "及格"
    else:
        level = "不及格"

    if level == "优":
        you += 1
    elif level == "良":
        liang += 1
    elif level == "中":
        zhong += 1
    elif level == "及格":
        jige += 1
    else:
        bujige += 1

print(f"优：{you} 人")
print(f"良：{liang} 人")
print(f"中：{zhong} 人")
print(f"及格：{jige} 人")
print(f"不及格：{bujige} 人")


# 任务3：10000以内水仙花数
print("\n===== 任务3：10000以内水仙花数 =====")
for num in range(1, 10000):
    s = str(num)
    n = len(s)
    total = 0
    for ch in s:
        digit = int(ch)
        total += digit ** n
    if total == num:
        print(num)



