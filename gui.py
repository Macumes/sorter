from tkinter import filedialog
import tkinter as tk
from sorter import sort_files
from tkinter import messagebox

# 创建主窗口
root = tk.Tk()

# 设置窗口标题
root.title("文件分类工具 V1.0")

# 设置窗口尺寸
root.geometry("600x400")

# 设置最小窗口尺寸
root.minsize(500, 350)

# 创建标题
title = tk.Label(
    root,
    text="文件自动分类工具",
    font=("Microsoft YaHei", 20, "bold")
)
title.pack(pady=20)

# 创建提示文字
label = tk.Label(
    root,
    text="请输入需要分类的文件夹路径"
)
label.pack(pady=5)

# 创建路径输入框
entry = tk.Entry(root, width=55)
entry.pack(pady=10)

# 定义选择文件夹的功能
def select_folder():
    folder = filedialog.askdirectory()

    if folder:
        entry.delete(0, tk.END)
        entry.insert(0, folder)


# 创建浏览按钮
browse_button = tk.Button(
    root,
    text="浏览文件夹",
    command=select_folder
)

browse_button.pack(pady=10)


def start_sort():
    folder = entry.get()

    if not folder.strip():
        messagebox.showwarning("提示", "请先选择文件夹")
        return

    try:
        count, skipped = sort_files(folder)

        messagebox.showinfo(
            "分类完成",
            f"成功复制：{count} 个文件\n"
            f"跳过同名文件：{skipped} 个\n"
            f"共处理：{count + skipped} 个文件"
        )

    except Exception as e:
        messagebox.showerror("运行错误", str(e))


sort_button = tk.Button(
    root,
    text="开始分类",
    command=start_sort,
    width=20,
    height=2
)

sort_button.pack(pady=15)

# 启动窗口事件循环
root.mainloop()
