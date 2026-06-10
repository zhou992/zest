# 导入tkinter库，用于创建图形界面
import tkinter as tk
# 导入弹窗组件（提示框、警告框）
from tkinter import messagebox
# 导入随机数，用来给新窗口随机位置
import random

# ======================== 全局变量 ========================
# 用来保存所有打开的窗口对象，方便最后统一销毁
all_windows = []

# ======================== 创建窗口函数 ========================
def create_window():
    """
    功能：创建一个新的问答窗口
    效果：每次调用都会多出一个窗口，并且位置随机
    """
    # 1. 创建一个新的主窗口
    win = tk.Tk()
    # 设置窗口标题
    win.title("你喜欢乒乓球吗？")
    # 窗口固定大小
    w, h = 300, 150

    # ---------- 随机位置 ----------
    # 获取屏幕宽高
    screen_w = win.winfo_screenwidth()
    screen_h = win.winfo_screenheight()
    # 随机生成x、y，保证窗口不出屏幕
    x = random.randint(0, screen_w - w)
    y = random.randint(0, screen_h - h)
    # 设置窗口大小+位置
    win.geometry(f"{w}x{h}+{x}+{y}")
    # --------------------------------

    # 2. 把新窗口加入全局列表，方便以后统一关闭
    all_windows.append(win)

    # 3. 自定义【右上角×】的行为
    def on_close():
        """
        当用户点窗口右上角×时：
        不关闭当前窗口，而是再新建一个随机位置的窗口
        """
        create_window()  # 再开一个，实现“越点越多”

    # 绑定窗口关闭事件到我们自定义的函数 on_close
    win.protocol("WM_DELETE_WINDOW", on_close)

    # 4. 添加文字标签：问题
    label = tk.Label(
        win,
        text="你喜欢乒乓球吗？",   # 显示的文字
        font=("宋体", 12)         # 字体和字号
    )
    label.pack(pady=30)  # 垂直居中，上下留30像素空白

    # 5. 【喜欢】按钮的逻辑
    def like():
        """
        点击“喜欢”后：
        1. 弹出恭喜提示
        2. 遍历所有窗口，全部销毁
        """
        # 弹出提示框
        messagebox.showinfo("结果", "恭喜哦")

        # 遍历全局列表，把所有窗口都关掉
        for w in all_windows:
            try:
                w.destroy()  # 销毁窗口
            except:
                pass  # 防止已经关闭的窗口报错

    # 6. 【不喜欢】按钮的逻辑
    def dislike():
        """
        点击“不喜欢”后：
        弹出警告，不让选
        """
        messagebox.showwarning("提示", "不许选这个，请重新选择")

    # 7. 创建【喜欢】按钮
    btn_like = tk.Button(
        win,
        text="喜欢",         # 按钮文字
        command=like,        # 点击执行 like()
        width=8               # 按钮宽度
    )
    btn_like.place(x=70, y=80)  # 手动定位：x=70, y=80

    # 8. 创建【不喜欢】按钮
    btn_dislike = tk.Button(
        win,
        text="不喜欢",
        command=dislike,
        width=8
    )
    btn_dislike.place(x=160, y=80)

# ======================== 程序入口 ========================
if __name__ == "__main__":
    # 第一次运行，创建第一个窗口
    create_window()
    # 启动GUI主循环，让窗口一直显示并等待点击
    tk.mainloop()