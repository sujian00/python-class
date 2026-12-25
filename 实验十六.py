"""实验十六：NumPy、Pandas、Matplotlib 数据分析综合实验

实验内容：
1. NumPy 一维/二维数组、切片、形状变换、广播和统计运算；
2. Pandas 读取 CSV、查看数据、选择列、处理缺失值和分组统计；
3. 计算数值列的平均值、最大值、最小值、中位数；
4. Matplotlib 绘制折线图、柱状图和散点图；
5. 完成一个读取、清洗、统计、可视化并输出结论的小案例。
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "实验十六_成绩.csv"
FIGURE_PATH = BASE_DIR / "实验十六_可视化.png"

plt.rcParams["font.sans-serif"] = [
    "Microsoft YaHei",
    "SimHei",
    "SimSun",
    "Arial Unicode MS",
]
plt.rcParams["axes.unicode_minus"] = False


def task1_numpy():
    print("=" * 72)
    print("任务 1：NumPy 数组操作")
    print("=" * 72)

    array1 = np.arange(1, 13)
    print("一维数组：", array1)

    array2 = array1.reshape(3, 4)
    print("二维数组：\n", array2)
    print("切片 array2[1:3, 1:3]：\n", array2[1:3, 1:3])
    print("形状变换为 2 行 6 列：\n", array2.reshape(2, 6))
    print("转置：\n", array2.T)
    print("广播运算 array2 + [10, 20, 30, 40]：\n", array2 + np.array([10, 20, 30, 40]))

    print(
        "统计运算：总和 =", array2.sum(),
        "平均值 =", array2.mean(),
        "最大值 =", array2.max(),
        "最小值 =", array2.min(),
        "中位数 =", np.median(array2),
    )


def task2_pandas():
    print("\n" + "=" * 72)
    print("任务 2：Pandas 读取 CSV、处理缺失值和分组统计")
    print("=" * 72)

    data = {
        "学号": ["2026001", "2026002", "2026003", "2026004", "2026005", "2026006"],
        "姓名": ["张三", "李四", "王五", "赵六", "钱七", "孙八"],
        "班级": ["一班", "一班", "二班", "二班", "三班", "三班"],
        "语文": [85, 92, np.nan, 78, 88, 90],
        "数学": [90, 85, 76, np.nan, 95, 88],
        "英语": [88, 94, 82, 90, np.nan, 92],
    }
    pd.DataFrame(data).to_csv(CSV_PATH, index=False, encoding="utf-8-sig")
    print("已生成示例 CSV：", CSV_PATH)

    df = pd.read_csv(CSV_PATH)
    print("\n前几行数据：")
    print(df.head())

    print("\n选择姓名、班级和三科成绩列：")
    print(df[["姓名", "班级", "语文", "数学", "英语"]])

    numeric_cols = ["语文", "数学", "英语"]
    print("\n处理前的缺失值数量：")
    print(df.isna().sum())

    df_filled = df.copy()
    df_filled[numeric_cols] = df_filled[numeric_cols].fillna(
        df_filled[numeric_cols].mean()
    )
    print("\n用各科平均分填充后的缺失值数量：")
    print(df_filled.isna().sum())

    group_mean = df_filled.groupby("班级")[numeric_cols].mean()
    print("\n按班级分组后的平均成绩：")
    print(group_mean)

    return df_filled, numeric_cols


def task3_statistics(df):
    print("\n" + "=" * 72)
    print("任务 3：数值列统计指标")
    print("=" * 72)

    math = df["数学"]
    stats = {
        "平均值": math.mean(),
        "最大值": math.max(),
        "最小值": math.min(),
        "中位数": math.median(),
    }
    for name, value in stats.items():
        print(f"数学{name}：{value:.2f}")

    df["总分"] = df[["语文", "数学", "英语"]].sum(axis=1)
    print("\n计算总分后的前 5 行：")
    print(df[["姓名", "班级", "总分"]].head())

    return stats, df


def task4_plot(df):
    print("\n" + "=" * 72)
    print("任务 4：Matplotlib 绘图")
    print("=" * 72)

    class_avg = df.groupby("班级")["总分"].mean()
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))

    axes[0].plot(df["姓名"], df["数学"], marker="o", label="数学成绩")
    axes[0].set_title("学生数学成绩折线图")
    axes[0].set_xlabel("姓名")
    axes[0].set_ylabel("分数")
    axes[0].tick_params(axis="x", rotation=30)
    axes[0].grid(True, alpha=0.3)
    axes[0].legend()

    axes[1].bar(
        class_avg.index,
        class_avg.values,
        color=["#4C72B0", "#DD8452", "#55A868"],
        label="平均总分",
    )
    axes[1].set_title("各班平均总分柱状图")
    axes[1].set_xlabel("班级")
    axes[1].set_ylabel("平均总分")
    axes[1].legend()

    axes[2].scatter(
        df["语文"],
        df["数学"],
        s=70,
        color="#8E44AD",
        label="学生",
    )
    axes[2].set_title("语文与数学成绩散点图")
    axes[2].set_xlabel("语文成绩")
    axes[2].set_ylabel("数学成绩")
    axes[2].legend()

    plt.tight_layout()
    plt.savefig(FIGURE_PATH, dpi=150, bbox_inches="tight")
    print("图表已保存到：", FIGURE_PATH)
    plt.show()

    return class_avg


def task5_summary(df, stats, class_avg):
    print("\n" + "=" * 72)
    print("任务 5：综合分析结论")
    print("=" * 72)

    best_class = class_avg.idxmax()
    print(f"学生人数：{len(df)} 人")
    print(f"平均总分最高的班级：{best_class}")
    print(f"该班平均总分：{class_avg.max():.2f}")
    print(f"数学平均分：{stats['平均值']:.2f}")
    print(f"数学最高分：{stats['最大值']:.2f}")
    print(f"数学最低分：{stats['最小值']:.2f}")
    print(
        "结论：通过 Pandas 清洗缺失数据并按班级分组，"
        "可以直观看出不同班级的平均总分差异，"
        "再用 Matplotlib 将数据可视化。"
    )


def main():
    task1_numpy()
    df, _ = task2_pandas()
    stats, df = task3_statistics(df)
    class_avg = task4_plot(df)
    task5_summary(df, stats, class_avg)


if __name__ == "__main__":
    main()
