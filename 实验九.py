from functools import reduce

# ========== 1. 定义函数：最大值、素数判断、阶乘、斐波那契 ==========
def my_max(a, b, c):
    """求三个数最大值"""
    return a if a >= b and a >= c else b if b >= c else c

def is_prime(n):
    """判断素数"""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def factorial_iter(n):
    """迭代阶乘"""
    res = 1
    for i in range(1, n + 1):
        res *= i
    return res

def fib(n):
    """返回前 n 项斐波那契数列"""
    if n <= 0:
        return []
    elif n == 1:
        return [1]
    lst = [1, 1]
    for i in range(2, n):
        lst.append(lst[-1] + lst[-2])
    return lst


# ========== 2. 默认参数、关键字参数、*args、**kwargs ==========
def func_default(a, b=10):
    print(f"默认参数：a={a}, b={b}")

def func_args(*args):
    print("可变位置参数 args：", args)

def func_kwargs(**kwargs):
    print("可变关键字参数 kwargs：", kwargs)


# ========== 3. 递归：阶乘 + 汉诺塔 ==========
def fact_rec(n):
    """递归阶乘"""
    if n == 0 or n == 1:
        return 1
    return n * fact_rec(n - 1)

def hanoi(n, src, mid, dst):
    """汉诺塔递归"""
    if n == 1:
        print(f"盘子 1：{src} → {dst}")
        return
    hanoi(n - 1, src, dst, mid)
    print(f"盘子 {n}：{src} → {dst}")
    hanoi(n - 1, mid, src, dst)


# ========== 4. lambda + map / filter / reduce ==========
def lambda_test():
    nums = [1, 2, 3, 4, 5, 6]
    # map：每个数平方
    m = list(map(lambda x: x ** 2, nums))
    # filter：保留偶数
    f = list(filter(lambda x: x % 2 == 0, nums))
    # reduce：累加求和
    r = reduce(lambda x, y: x + y, nums)
    print("map 平方：", m)
    print("filter 偶数：", f)
    print("reduce 求和：", r)


# ========== 5. 简单装饰器 ==========
def deco(func):
    def wrapper(*args, **kwargs):
        print("==== 函数执行前 ====")
        ret = func(*args, **kwargs)
        print("==== 函数执行后 ====")
        return ret
    return wrapper

@deco
def hello(name):
    print(f"hello, {name}")
# ---------------- 测试入口 ----------------
if __name__ == "__main__":
    print("=== 任务1测试 ===")
    print("最大值：", my_max(12, 45, 27))
    print("7 是否素数：", is_prime(7))
    print("迭代阶乘 5：", factorial_iter(5))
    print("斐波那契前 8 项：", fib(8))

    print("\n=== 任务2测试 ===")
    func_default(5)
    func_default(5, b=20)
    func_args(1, 2, 3, "hi")
    func_kwargs(name="小明", age=18)

    print("\n=== 任务3测试 ===")
    print("递归阶乘 5：", fact_rec(5))
    print("汉诺塔 n=3：")
    hanoi(3, "A", "B", "C")

    print("\n=== 任务4测试 ===")
    lambda_test()

    print("\n=== 任务5测试 ===")
    hello("张三")


