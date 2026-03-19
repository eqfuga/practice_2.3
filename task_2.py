import tkinter as tk
import psutil
import threading
import time

class SimpleMonitor:
    def __init__(self, root):
        self.root = root
        self.root.title("Монитор системы")
        self.root.geometry("250x150")

        self.cpu_label = tk.Label(root, text="1) Загрузка CPU: 0%", font=("Arial", 11))
        self.cpu_label.pack(pady=5)
        
        self.ram_label = tk.Label(root, text="2) Использовано RAM: 0%", font=("Arial", 11))
        self.ram_label.pack(pady=5)
        
        self.disk_label = tk.Label(root, text="3) Загруженность диска: 0%", font=("Arial", 11))
        self.disk_label.pack(pady=5)

        self.btn = tk.Button(root, text="Обновить", command=self.update)
        self.btn.pack(pady=10)

        self.update()
        
    def update(self):
        cpu = psutil.cpu_percent()
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')

        self.cpu_label.config(text=f"1) Загрузка CPU: {cpu}%")
        self.ram_label.config(text=f"2) Использовано RAM: {memory.percent}%")
        self.disk_label.config(text=f"3) Загруженность диска: {disk.percent}%")

if __name__ == "__main__":
    root = tk.Tk()
    app = SimpleMonitor(root)
    root.mainloop()