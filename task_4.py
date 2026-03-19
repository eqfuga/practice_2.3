import tkinter as tk
from tkinter import scrolledtext
import requests

def get_profile():
    user = entry.get()
    try:
        r = requests.get(f"https://api.github.com/users/{user}").json()
        if 'login' in r:
            output.insert(tk.END, f"\nИмя: {r.get('name','Нет')}")
            output.insert(tk.END, f"\nСсылка: {r['html_url']}")
            output.insert(tk.END, f"\nРепозиториев: {r['public_repos']}")
            output.insert(tk.END, f"\nПодписчиков: {r['followers']}")
            output.insert(tk.END, f"\nПодписок: {r['following']}\n")
        else:
            output.insert(tk.END, "\nНе найден\n")
    except:
        output.insert(tk.END, "\nОшибка\n")

def get_repos():
    user = entry.get()
    try:
        r = requests.get(f"https://api.github.com/users/{user}/repos").json()
        if isinstance(r, list):
            for repo in r[:5]:
                output.insert(tk.END, f"\n{repo['name']}")
                output.insert(tk.END, f"\nСсылка: {repo['html_url']}")
                output.insert(tk.END, f"\nЯзык: {repo.get('language','Не указан')}")
                output.insert(tk.END, f"\nТип: {'Приватный' if repo['private'] else 'Публичный'}\n")
        else:
            output.insert(tk.END, "\nОшибка\n")
    except:
        output.insert(tk.END, "\nОшибка\n")

def search():
    query = entry.get()
    try:
        r = requests.get("https://api.github.com/search/repositories", params={"q": query}).json()
        for item in r.get('items', [])[:5]:
            output.insert(tk.END, f"\n{item['full_name']}")
            output.insert(tk.END, f"\nСсылка: {item['html_url']}")
            output.insert(tk.END, f"\nЯзык: {item.get('language','Не указан')}\n")
    except:
        output.insert(tk.END, "\nОшибка\n")

root = tk.Tk()
root.title("GitHub Explorer")
root.geometry("600x500")

entry = tk.Entry(root, width=50)
entry.pack(pady=10)

btn_frame = tk.Frame(root)
btn_frame.pack()

tk.Button(btn_frame, text="1. Профиль", command=get_profile).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="2. Репозитории", command=get_repos).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="3. Поиск", command=search).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="0. Выход", command=root.quit).pack(side=tk.LEFT, padx=5)

output = scrolledtext.ScrolledText(root, height=20, font=("Courier", 10))
output.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

root.mainloop()