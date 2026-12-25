import tkinter as tk
from tkinter import filedialog, messagebox

class NotepadApp:
    def __init__(self, root):
        self.root = root
        self.root.title("简易记事本（GUI实验）")
        self.root.geometry("700x500")
        self.file_path = None

        # 1. 菜单栏
        menubar = tk.Menu(root)
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="打开", command=self.open_file)
        file_menu.add_command(label="保存", command=self.save_file)
        file_menu.add_separator()
        file_menu.add_command(label="退出", command=self.quit_app)
        menubar.add_cascade(label="文件", menu=file_menu)
        self.root.config(menu=menubar)

        # 2. 文本编辑区
        self.text = tk.Text(root, wrap=tk.WORD, font=("SimSun", 11))
        self.text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # 下方附加区域：Canvas绘图 + Listbox待办
        frame_bottom = tk.Frame(root)
        frame_bottom.pack(fill=tk.X, padx=5, pady=5)

        # Canvas 绘图
        self.canvas = tk.Canvas(frame_bottom, width=200, height=120, bg="white")
        self.canvas.pack(side=tk.LEFT, padx=5)
        self.canvas.create_rectangle(20, 20, 80, 80, fill="lightblue")
        self.canvas.create_oval(100, 20, 160, 80, fill="pink")

        # Listbox 待办事项
        todo_frame = tk.Frame(frame_bottom)
        todo_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        self.todo_entry = tk.Entry(todo_frame)
        self.todo_entry.pack(fill=tk.X)
        self.todo_list = tk.Listbox(todo_frame, height=5)
        self.todo_list.pack(fill=tk.BOTH, expand=True)
        btn_add = tk.Button(todo_frame, text="添加待办", command=self.add_todo)
        btn_del = tk.Button(todo_frame, text="删除选中", command=self.del_todo)
        btn_add.pack(side=tk.LEFT)
        btn_del.pack(side=tk.RIGHT)

    # 打开文件
    def open_file(self):
        path = filedialog.askopenfilename(filetypes=[("文本文件", "*.txt"), ("所有文件", "*.*")])
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
            self.text.delete(1.0, tk.END)
            self.text.insert(tk.END, content)
            self.file_path = path
            messagebox.showinfo("提示", f"已打开：{path}")
        except Exception as e:
            messagebox.showerror("打开失败", f"错误：{str(e)}")

    # 保存文件
    def save_file(self):
        if self.file_path is None:
            self.file_path = filedialog.asksaveasfilename(defaultextension=".txt",
                filetypes=[("文本文件", "*.txt")])
            if not self.file_path:
                return
        try:
            content = self.text.get(1.0, tk.END)
            with open(self.file_path, "w", encoding="utf-8") as f:
                f.write(content)
            messagebox.showinfo("提示", "保存成功")
        except Exception as e:
            messagebox.showerror("保存失败", f"错误：{str(e)}")

    # 退出
    def quit_app(self):
        if messagebox.askokcancel("确认", "确定要退出吗？"):
            self.root.destroy()

    # 待办：添加
    def add_todo(self):
        task = self.todo_entry.get().strip()
        if task == "":
            messagebox.showwarning("警告", "待办内容不能为空")
            return
        self.todo_list.insert(tk.END, task)
        self.todo_entry.delete(0, tk.END)

    # 待办：删除选中项
    def del_todo(self):
        sel = self.todo_list.curselection()
        if not sel:
            messagebox.showwarning("警告", "请先选中一条待办")
            return
        self.todo_list.delete(sel)

if __name__ == "__main__":
    root = tk.Tk()
    app = NotepadApp(root)
    root.mainloop()
