import csv
import json
import os
from pathlib import Path


def task1_csv():
    """任务1：读写CSV，统计、筛选数据"""
    print("===== 任务1 CSV读写与统计 =====")
    data = [
        ["name", "score"],
        ["zhangsan", 85],
        ["lisi", 92],
        ["wangwu", 78],
        ["zhaoliu", 95]
    ]
    with open("score.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(data)

    scores = []
    with open("score.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            s = int(row["score"])
            scores.append(s)
            if s >= 90:
                print(f"优秀：{row['name']}，分数：{s}")

    print(f"平均分：{sum(scores)/len(scores):.2f}")
    print(f"最高分：{max(scores)}，最低分：{min(scores)}\n")


def task2_json():
    """任务2：字典列表保存为JSON，再读回Python对象"""
    print("===== 任务2 JSON读写 =====")
    stu_list = [
        {"name": "zhangsan", "age": 18, "score": 85},
        {"name": "lisi", "age": 19, "score": 92}
    ]
    with open("student.json", "w", encoding="utf-8") as f:
        json.dump(stu_list, f, ensure_ascii=False, indent=2)

    with open("student.json", "r", encoding="utf-8") as f:
        obj = json.load(f)
    print("读取得到的对象：", obj)
    print("对象类型：", type(obj), "\n")


def task3_bin_copy():
    """任务3：二进制复制文件并校验大小
    注意：把 test.jpg 换成你本地真实存在的文件路径，
    如果不想用图片，可以换成任意文件
    """
    print("===== 任务3 二进制文件复制 =====")
    src = "test.jpg"
    dst = "copy_test.jpg"
    try:
        with open(src, "rb") as f_in:
            data = f_in.read()
        with open(dst, "wb") as f_out:
            f_out.write(data)

        size1 = os.path.getsize(src)
        size2 = os.path.getsize(dst)
        print(f"原文件大小：{size1} 字节")
        print(f"复制后大小：{size2} 字节")
        if size1 == size2:
            print("✅ 文件复制成功，大小一致\n")
        else:
            print("❌ 复制出错，大小不一致\n")
    except FileNotFoundError:
        print(f"警告：找不到源文件 {src}，跳过本任务！请修改路径后再运行\n")


def task4_dir_stat():
    """任务4：遍历目录，统计文件数量、后缀分布"""
    print("===== 任务4 目录文件统计 =====")
    folder = "."
    p = Path(folder)
    suffix_count = {}
    total = 0
    for f in p.rglob("*"):
        if f.is_file():
            total += 1
            suf = f.suffix.lower()
            suffix_count[suf] = suffix_count.get(suf, 0) + 1
    print(f"总文件数量：{total}")
    print("后缀统计：")
    for k, v in suffix_count.items():
        print(f"{k} : {v}")
    print()


def task5_student_score():
    """任务5 综合：学生成绩CSV读写与统计"""
    print("===== 任务5 综合：学生成绩CSV读写统计 =====")
    FILE_NAME = "students_score.csv"

    # 初始化成绩表
    rows = [
        ["学号", "姓名", "语文", "数学", "英语"],
        ["202601", "张三", 80, 90, 88],
        ["202602", "李四", 92, 85, 94],
        ["202603", "王五", 76, 70, 82],
        ["202604", "赵六", 95, 96, 93]
    ]
    with open(FILE_NAME, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerows(rows)
    print("初始化成绩文件完成")

    all_stu = []
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            chinese = int(r["语文"])
            math = int(r["数学"])
            english = int(r["英语"])
            total = chinese + math + english
            avg = total / 3
            all_stu.append({
                "学号": r["学号"],
                "姓名": r["姓名"],
                "语文": chinese,
                "数学": math,
                "英语": english,
                "总分": total,
                "平均分": round(avg, 2)
            })

    print("\n全部学生成绩汇总：")
    for s in all_stu:
        print(f"{s['姓名']} | 总分：{s['总分']}，平均分：{s['平均分']}")

    print("\n总分大于250的学生：")
    for s in all_stu:
        if s["总分"] > 250:
            print(s)


if __name__ == "__main__":
    task1_csv()
    task2_json()
    task3_bin_copy()
    task4_dir_stat()
    task5_student_score()
