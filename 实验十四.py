import tkinter as tk

root = tk.Tk()
root.title("加法计算器 GUI 实验")
root.geometry("340x220")
root.resizable(False, False)  # 固定窗口大小

def add_calc():
    """按钮点击回调函数"""
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        result = num1 + num2
        label_res.config(text=f"计算结果：{num1} + {num2} = {result}")
    except ValueError:
        label_res.config(text="⚠️ 请输入合法数字！")

# 使用 grid 布局摆放组件
tk.Label(root, text="数字一：", font=("SimSun", 11)).grid(row=0, column=0, padx=10, pady=10)
entry1 = tk.Entry(root, font=("SimSun", 11))
entry1.grid(row=0, column=1, padx=10, pady=10)

tk.Label(root, text="数字二：", font=("SimSun", 11)).grid(row=1, column=0, padx=10, pady=10)
entry2 = tk.Entry(root, font=("SimSun", 11))
entry2.grid(row=1, column=1, padx=10, pady=10)

btn_add = tk.Button(root, text="计算相加", command=add_calc, font=("SimSun", 11))
btn_add.grid(row=2, column=0, columnspan=2, pady=10)

label_res = tk.Label(root, text="等待进行计算", font=("SimSun", 11))
label_res.grid(row=3, column=0, columnspan=2, pady=5)

root.mainloop()
