"""实验八：正则表达式综合应用

1. 验证手机号、邮箱、身份证号；
2. 从混合文本中提取数字、英文单词、日期；
3. 敏感词替换与空白压缩；
4. 用分组解析访问日志中的日期、URL 等信息；
5. 统计课程评论中符合指定正则模式的内容数量。
"""

import csv
import re
from collections import Counter
from datetime import datetime
from pathlib import Path


DATA_DIR = Path.home() / "Downloads"

PHONE_RE = re.compile(r"^1[3-9][0-9]{9}$")
EMAIL_RE = re.compile(
    r"^[A-Za-z0-9]+(?:[._%+-][A-Za-z0-9]+)*"
    r"@(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+[A-Za-z]{2,}$"
)
ID_RE = re.compile(
    r"^[1-9][0-9]{5}(?:18|19|20)[0-9]{2}"
    r"(?:0[1-9]|1[0-2])(?:0[1-9]|[12][0-9]|3[01])"
    r"[0-9]{3}[0-9X]$"
)

LOG_RE = re.compile(
    r"^(?P<date>[0-9]{4}-[0-9]{2}-[0-9]{2})\s+"
    r"(?P<time>[0-9]{2}:[0-9]{2}:[0-9]{2})\s+"
    r"(?P<ip>[0-9]{1,3}(?:\.[0-9]{1,3}){3})\s+"
    r"(?P<method>[A-Z]+)\s+"
    r"(?P<url>https?://\S+)\s+"
    r"(?P<status>[0-9]{3})\s+"
    r"(?P<elapsed>[0-9.]+)$"
)


def read_text(filename):
    """读取指定文本文件，统一使用 UTF-8。"""
    path = DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"找不到数据文件：{path}")
    return path.read_text(encoding="utf-8")


def is_valid_id(value):
    """校验 18 位身份证的格式和出生日期；本题不校验校验位。"""
    if not ID_RE.match(value):
        return False
    try:
        datetime.strptime(value[6:14], "%Y%m%d")
    except ValueError:
        return False
    return True


def task1_validate():
    print("\n" + "=" * 72)
    print("任务 1：验证手机号、邮箱、身份证号")
    print("=" * 72)

    path = DATA_DIR / "01_待验证清单.csv"
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))

    counters = Counter()
    for row in rows:
        kind = row["类型"].strip()
        value = row["取值"].strip()

        if kind == "手机号":
            ok = bool(PHONE_RE.match(value))
        elif kind == "邮箱":
            ok = bool(EMAIL_RE.match(value))
        elif kind == "身份证号":
            ok = is_valid_id(value)
        else:
            ok = False

        counters[(kind, ok)] += 1
        result = "通过" if ok else "不通过"
        print(f"{row['序号']:>2}. {kind:<4} {value:<32} {result}")

    print("-" * 72)
    for kind in ("手机号", "邮箱", "身份证号"):
        passed = counters[(kind, True)]
        failed = counters[(kind, False)]
        print(f"{kind}：通过 {passed} 个，不通过 {failed} 个")


def task2_extract():
    print("\n" + "=" * 72)
    print("任务 2：从混合文本中提取数字、英文单词和日期")
    print("=" * 72)

    text = read_text("02_混合文本.txt")

    numbers = re.findall(r"[0-9]+(?:\.[0-9]+)?", text)
    words = re.findall(r"[A-Za-z]+(?:[-'][A-Za-z]+)*", text)
    dates = re.findall(
        r"[0-9]{4}[-/][0-9]{1,2}[-/][0-9]{1,2}"
        r"|[0-9]{4}年[0-9]{1,2}月[0-9]{1,2}日",
        text,
    )

    print(f"数字（{len(numbers)} 个）：")
    print(numbers)
    print(f"\n英文单词（{len(words)} 个）：")
    print(words)
    print(f"\n日期（{len(dates)} 个）：")
    print(dates)


def task3_clean():
    print("\n" + "=" * 72)
    print("任务 3：敏感词替换与空白压缩")
    print("=" * 72)

    text = read_text("03_违规留言.txt")
    sensitive_words = ["广告", "代考", "代写", "刷单", "免费领取", "兼职", "加微信"]

    first = re.search(r"广告|代考|代写|刷单", text)
    if first:
        print(f"首次出现的敏感词：{first.group()}（位置 {first.start()}）")

    cleaned = text
    replace_count = 0
    for word in sensitive_words:
        replace_count += len(re.findall(word, cleaned))
        cleaned = re.sub(word, "***", cleaned)

    compressed = re.sub(r"\s+", " ", cleaned).strip()
    print(f"共替换敏感词 {replace_count} 处。")
    print("处理后的文本：")
    print(compressed)


def task4_parse_logs():
    print("\n" + "=" * 72)
    print("任务 4：用分组解析访问日志")
    print("=" * 72)

    text = read_text("04_访问日志.txt")
    records = []

    for line in text.splitlines():
        match = LOG_RE.match(line.strip())
        if match:
            records.append(match.groupdict())

    if records:
        print("第一条日志的分组结果：")
        print(records[0])

    print("\n日期        时间      IP               方法   状态  URL")
    print("-" * 72)
    for record in records:
        print(
            f"{record['date']}  {record['time']}  "
            f"{record['ip']:<15} {record['method']:<5} "
            f"{record['status']}   {record['url']}"
        )

    status_counter = Counter(record["status"] for record in records)
    print("-" * 72)
    print(f"共解析 {len(records)} 条日志；状态码统计：{dict(status_counter)}")


def task5_count_comments():
    print("\n" + "=" * 72)
    print("任务 5：统计课程评论中符合指定正则模式的内容")
    print("=" * 72)

    text = read_text("05_课程评论.txt")
    patterns = {
        "邮箱地址": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        "话题标签": r"#[^#\s]+#",
        "手机号": r"(?<![0-9])1[3-9][0-9]{9}(?![0-9])",
        "re 函数引用": r"\bre\.[A-Za-z_][A-Za-z0-9_]*\b",
    }

    for name, pattern in patterns.items():
        matches = re.findall(pattern, text)
        print(f"{name}：{len(matches)} 个")
        if matches:
            print(f"  示例：{matches[:8]}")

    regex_lines = re.findall(r"^.*正则.*$", text, flags=re.MULTILINE)
    print(f"包含“正则”的行：{len(regex_lines)} 行")


def main():
    task1_validate()
    task2_extract()
    task3_clean()
    task4_parse_logs()
    task5_count_comments()


if __name__ == "__main__":
    main()
