import tkinter as tk
from tkinter import scrolledtext
import requests
from datetime import datetime

class SimpleMonitorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Проверка доступности сайтов")
        self.root.geometry("600x400")
        
        self.urls = [
            "https://github.com/",
            "https://www.binance.com/en",
            "https://tomtit.tomsk.ru/",
            "https://jsonplaceholder.typicode.com/",
            "https://moodle.tomtit-tomsk.ru/"
        ]
        
        self.create_widgets()
        
    def create_widgets(self):
        title_label = tk.Label(
            self.root,
            text="Мониторинг доступности сайтов",
            font=("Arial", 14, "bold")
        )
        title_label.pack(pady=10)

        self.check_button = tk.Button(
            self.root,
            text="Проверить сайты",
            command=self.check_all_urls,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 11),
            padx=20,
            pady=5
        )
        self.check_button.pack(pady=10)

        self.result_text = scrolledtext.ScrolledText(
            self.root,
            width=70,
            height=15,
            font=("Courier", 10)
        )
        self.result_text.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        info_label = tk.Label(
            self.root,
            text=f"Всего сайтов для проверки: {len(self.urls)}",
            font=("Arial", 9),
            fg="gray"
        )
        info_label.pack(pady=5)
        
    def check_url(self, url):
        """Проверка доступности одного URL"""
        try:
            response = requests.get(url)
            code = response.status_code
            
            if code == 200:
                status = "доступен"
            elif code == 403:
                status = "вход запрещен"
            elif code == 404:
                status = "не найден"
            else:
                status = "не доступен"
                
            return f"{url} – {status} – {code}"
            
        except:
            return f"{url} – не доступен – ошибка"
            
    def check_all_urls(self):
        """Проверка всех URL из списка"""
        self.result_text.delete(1.0, tk.END)

        current_time = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
        self.result_text.insert(tk.END, f"Проверка от {current_time}\n")
        self.result_text.insert(tk.END, "-" * 50 + "\n\n")
        
        for url in self.urls:
            result = self.check_url(url)
            self.result_text.insert(tk.END, result + "\n\n")

        self.check_button.config(text="Проверить снова")
        
def main():
    root = tk.Tk()
    app = SimpleMonitorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()