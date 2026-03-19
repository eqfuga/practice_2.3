import tkinter as tk
from tkinter import messagebox, simpledialog, scrolledtext
import requests
import json
import os

SAVE_FILE = "save.json"

class CurrencyMonitor:
    def __init__(self, root):
        self.root = root
        self.root.title("Мониторинг валют")
        self.root.geometry("600x400")
        
        self.groups = self.load_groups()
        
        self.create_widgets()
        
    def load_groups(self):
        if os.path.exists(SAVE_FILE):
            try:
                with open(SAVE_FILE, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def save_groups(self):
        with open(SAVE_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.groups, f)
    
    def get_currencies(self):
        try:
            response = requests.get("https://www.cbr-xml-daily.ru/daily_json.js")
            return response.json()['Valute']
        except:
            messagebox.showerror("Ошибка", "Ошибка получения данных!")
            return None
    
    def create_widgets(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Меню", menu=file_menu)
        file_menu.add_command(label="Выход", command=self.root.quit)

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        
        buttons = [
            ("1. Все валюты", self.show_all),
            ("2. Найти по коду", self.find_by_code),
            ("3. Создать группу", self.create_group),
            ("4. Мои группы", self.show_groups),
            ("5. Добавить в группу", self.add_to_group),
            ("6. Удалить из группы", self.remove_from_group),
        ]
        
        for text, command in buttons:
            btn = tk.Button(btn_frame, text=text, width=20, command=command)
            btn.pack(pady=2)

        self.output = scrolledtext.ScrolledText(self.root, height=15, font=("Courier", 10))
        self.output.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
    def clear_output(self):
        self.output.delete(1.0, tk.END)
    
    def print(self, text):
        self.output.insert(tk.END, text + "\n")
    
    def show_all(self):
        self.clear_output()
        data = self.get_currencies()
        if data:
            for code, val in data.items():
                self.print(f"{code} - {val['Name']}: {val['Value']} руб.")
    
    def find_by_code(self):
        self.clear_output()
        data = self.get_currencies()
        if data:
            code = simpledialog.askstring("Поиск", "Введите код валюты:").upper()
            if code and code in data:
                val = data[code]
                self.print(f"{code} - {val['Name']}: {val['Value']} руб.")
            else:
                self.print("Не найдено")
    
    def create_group(self):
        name = simpledialog.askstring("Создать группу", "Название группы:")
        if name:
            self.groups[name] = []
            self.save_groups()
            messagebox.showinfo("Успех", "Группа создана")
    
    def show_groups(self):
        self.clear_output()
        if self.groups:
            for g_name, g_list in self.groups.items():
                self.print(f"{g_name}: {g_list}")
        else:
            self.print("Нет групп")
    
    def add_to_group(self):
        if not self.groups:
            messagebox.showwarning("Внимание", "Сначала создайте группу")
            return
        
        self.clear_output()
        self.print("Группы: " + ", ".join(self.groups.keys()))
        
        g_name = simpledialog.askstring("Добавление", "Введите название группы:")
        if g_name in self.groups:
            data = self.get_currencies()
            if data:
                code = simpledialog.askstring("Добавление", "Код валюты:").upper()
                if code in data:
                    self.groups[g_name].append(code)
                    self.save_groups()
                    messagebox.showinfo("Успех", "Добавлено")
                else:
                    self.print("Нет такой валюты")
        else:
            self.print("Нет такой группы")
    
    def remove_from_group(self):
        if not self.groups:
            messagebox.showwarning("Внимание", "Нет групп")
            return
        
        self.clear_output()
        self.print("Группы: " + ", ".join(self.groups.keys()))
        
        g_name = simpledialog.askstring("Удаление", "Введите название группы:")
        if g_name in self.groups and self.groups[g_name]:
            self.print(f"Валюты: {self.groups[g_name]}")
            code = simpledialog.askstring("Удаление", "Код валюты для удаления:").upper()
            if code in self.groups[g_name]:
                self.groups[g_name].remove(code)
                self.save_groups()
                messagebox.showinfo("Успех", "Удалено")
            else:
                self.print("Нет такой валюты в группе")
        else:
            self.print("Группа пустая или не существует")

if __name__ == "__main__":
    root = tk.Tk()
    app = CurrencyMonitor(root)
    root.mainloop()