import tkinter as tk
from tkinter import ttk, messagebox
import string
import random

class PasswordGeneratorApp:
    def __init__(self, master):
        self.master = master
        master.title("随机密码生成器")
        
        # 字符类型选择
        options_frame = ttk.LabelFrame(master, text="密码组合")
        options_frame.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        self.var_upper = tk.BooleanVar(value=True)
        self.var_lower = tk.BooleanVar(value=True)
        self.var_digits = tk.BooleanVar(value=True)
        self.var_symbols = tk.BooleanVar(value=True)

        ttk.Checkbutton(options_frame, text="大写字母 (A-Z)", variable=self.var_upper).grid(row=0, column=0, sticky="w")
        ttk.Checkbutton(options_frame, text="小写字母 (a-z)", variable=self.var_lower).grid(row=1, column=0, sticky="w")
        ttk.Checkbutton(options_frame, text="数字 (0-9)", variable=self.var_digits).grid(row=2, column=0, sticky="w")
        ttk.Checkbutton(options_frame, text="特殊符号 (~!@#$%^&*()+_=_. )", variable=self.var_symbols).grid(row=3, column=0, sticky="w")

        # 密码长度设置
        length_frame = ttk.Frame(master)
        length_frame.grid(row=1, column=0, padx=10, pady=5, sticky="w")
        ttk.Label(length_frame, text="密码长度:").grid(row=0, column=0)
        self.length_spin = ttk.Spinbox(length_frame, from_=8, to=64, width=5)
        self.length_spin.grid(row=0, column=1, padx=5)
        self.length_spin.set(8)

        # 生成按钮
        ttk.Button(master, text="生成密码", command=self.generate_passwords).grid(row=2, column=0, pady=10)

        # 输出结果
        self.output_text = tk.Text(master, height=12, width=50, state="normal")
        self.output_text.grid(row=3, column=0, padx=10, pady=10)

    def generate_passwords(self):
        # 获取用户设置
        char_types = {
            "upper": self.var_upper.get(),
            "lower": self.var_lower.get(),
            "digits": self.var_digits.get(),
            "symbols": self.var_symbols.get()
        }
        
        # 验证输入
        if not any(char_types.values()):
            messagebox.showerror("错误", "至少需要选择一种字符类型！")
            return
        
        try:
            length = int(self.length_spin.get())
            if length < 8:
                raise ValueError
        except ValueError:
            messagebox.showerror("错误", "密码长度必须为≥8的整数！")
            return

        # 构建字符池
        chars = []
        if char_types["upper"]: chars.extend(string.ascii_uppercase)
        if char_types["lower"]: chars.extend(string.ascii_lowercase)
        if char_types["digits"]: chars.extend(string.digits)
        if char_types["symbols"]: chars.extend('~!@#$%^&*()+_=_.')

        # 生成密码
        passwords = []
        for _ in range(10):
            password = ''.join(random.choice(chars) for _ in range(length))
            passwords.append(password)

        # 显示结果
        self.output_text.config(state="normal")
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, "\n".join(passwords))
        self.output_text.config(state="disabled")

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()