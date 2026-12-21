import unittest
import pdb

# 自定义异常
class MyError(Exception):
    pass

def test_exception():
    try:
        num1 = int(input("被除数："))
        num2 = int(input("除数："))
        res = num1 / num2
        if res < 0:
            raise MyError("结果不能为负数")

        with open("test.txt", "r", encoding="utf-8") as f:
            print("文件内容：", f.read())
    except ZeroDivisionError:
        print("捕获：除零异常")
    except ValueError:
        print("捕获：类型转换异常")
    except FileNotFoundError:
        print("捕获：文件不存在")
    except MyError as e:
        print("捕获自定义异常：", e)
    else:
        print("else：没有异常才执行")
    finally:
        print("finally：无论有无异常都会执行")


# assert 断言
def check_age(age):
    assert age >= 0, "年龄不能为负数"
    print(f"年龄合法：{age}")


# 求和函数（任务4）
def sum_list(lst):
    # 如需命令行调试，可取消下面这行的注释
    # pdb.set_trace()
    s = 0
    for i in lst:
        s += i
    return s


# 单元测试
class TestSumList(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(sum_list([1, 2, 3]), 6)
    def test_empty(self):
        self.assertEqual(sum_list([]), 0)
    def test_single(self):
        self.assertEqual(sum_list([5]), 5)


if __name__ == "__main__":
    print("===== 异常捕获测试 =====")
    test_exception()

    print("\n===== assert 断言测试 =====")
    try:
        check_age(16)
        check_age(-3)
    except AssertionError as e:
        print("断言失败：", e)

    print("\n===== 开始单元测试 =====")
    unittest.main()

