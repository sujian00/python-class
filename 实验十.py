# 任务1：定义 Student 类，属性、方法，创建对象测试
class Student:
    def __init__(self, name, age, score):
        self.name = name
        self.age = age
        self.score = score

    def show_info(self):
        print(f"姓名：{self.name}，年龄：{self.age}，成绩：{self.score}")

    # 任务4：实现 __str__
    def __str__(self):
        return f"Student(name={self.name}, age={self.age}, score={self.score})"

    # 任务4：实现 __len__，这里定义为成绩的长度（几位数字）
    def __len__(self):
        return len(str(self.score))


# 任务1测试
s1 = Student("张三", 18, 92)
print("===== 任务1 测试 Student 类 =====")
s1.show_info()
print(str(s1))
print("成绩数字长度：", len(s1))
print()


# 任务2：父类 + 子类，继承、方法重写
class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"我是 {self.name}，我是一个普通人。")


class Teacher(Person):
    # 子类重写方法
    def introduce(self):
        print(f"我是 {self.name}，我是一名老师。")


class Stu(Person):
    def introduce(self):
        print(f"我是 {self.name}，我是一名学生。")


print("===== 任务2、3 继承 + 重写 + 多态 =====")
p = Person("老王")
t = Teacher("李老师")
stu = Stu("小明")

# 多态：同样调用 introduce，不同对象表现不一样
for obj in [p, t, stu]:
    obj.introduce()
print()


# 任务5：综合设计：学生成绩管理系统
class ScoreManager:
    def __init__(self):
        self.stu_list = []

    def add_student(self, stu: Student):
        self.stu_list.append(stu)

    def show_all(self):
        print("----- 所有学生信息 -----")
        for s in self.stu_list:
            s.show_info()

    def get_avg_score(self):
        if not self.stu_list:
            return 0
        total = sum(s.score for s in self.stu_list)
        return total / len(self.stu_list)


print("===== 任务5 学生成绩管理系统 =====")
manager = ScoreManager()
manager.add_student(Student("张三", 18, 92))
manager.add_student(Student("李四", 19, 85))
manager.add_student(Student("王五", 18, 78))
manager.show_all()
print(f"平均分：{manager.get_avg_score():.2f}")


