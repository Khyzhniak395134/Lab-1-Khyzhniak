#Хижняк Тарас Володимирович, курс 3.

import math
import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
import numpy as np

#Функції
def f(x):
    if 5*x - 3 <= 0:
        return float('nan')
    return math.log(5*x - 3) - 0.1*x*(1 + x)

def df(x):
    return 5/(5*x - 3) - 0.1*(1 + 2*x)

#Метод дихотомії
def bisection(a, b, eps):
    fa, fb = f(a), f(b)
    if math.isnan(fa) or math.isnan(fb) or fa * fb > 0:
        return None, None
    n = 0
    while (b - a)/2 > eps:
        c = (a + b)/2
        fc = f(c)
        n += 1
        if abs(fc) < 1e-14:
            break
        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc
    return (a + b)/2, n

#Метод Ньютона
def newton(x0, eps, max_iter=1000):
    x = x0
    for n in range(max_iter):
        fx, dfx = f(x), df(x)
        if math.isnan(fx) or math.isnan(dfx) or abs(dfx) < 1e-12:
            return None, None
        x1 = x - fx/dfx
        if abs(x1 - x) < eps:
            return x1, n+1
        x = x1
    return None, None

#Метод простої ітерації
def iteration(x0, lam, eps, max_iter=10000):
    x = x0
    for n in range(max_iter):
        fx = f(x)
        if math.isnan(fx):
            return None, None
        x1 = x - lam * fx
        if abs(x1 - x) < eps:
            return x1, n+1
        x = x1
    return None, None

#Побудова графіка
def plot_graph(roots):
    plt.ioff()  #вимикає інтерактивний режим
    x = np.linspace(0.7, 6, 400)
    y = [f(xi) for xi in x]

    plt.figure(figsize=(6.5, 4.5))
    plt.plot(x, y, 'b', label='f(x) = ln(5x - 3) - 0.1x(1+x)')
    plt.axhline(0, color='black', linewidth=0.8)

    colors = ['red', 'green', 'orange']
    for i, r in enumerate(roots):
        if r is not None:
            plt.scatter(r, f(r), color=colors[i], s=60, label=f'x={r:.4f}')

    plt.title("Графік функції з позначеними коренями")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.show(block=True)

#Основна функція
def calculate():
    try:
        eps = float(entry_eps.get())
        if eps <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Помилка", "Введіть коректне число для ε.")
        return

    results = []
    #Два інтервали для двох коренів
    for start, interval, lam in [(0.8, (0.61, 1.5), 0.1), (5.0, (4.5, 6.0), 0.06)]:
        xb, nb = bisection(*interval, eps)
        xn, nn = newton(start, eps)
        xi, ni = iteration(start, lam, eps)
        results.append({"b": (xb, nb), "n": (xn, nn), "i": (xi, ni)})

    #Оновлення таблиці
    for row in table.get_children():
        table.delete(row)

    for idx, res in enumerate(results, start=1):
        for method, (x, n) in res.items():
            if x is not None:
                table.insert("", "end", values=(
                    f"Корінь {idx}",
                    {"b":"Дихотомія", "n":"Ньютон", "i":"Ітерації"}[method],
                    f"{eps:.5f}",
                    n,
                    f"{x:.6f}",
                    f"{f(x):.2e}"
                ))

    #Побудова графіка
    plot_graph([r["b"][0] for r in results])

#Інтерфейс
root = tk.Tk()
root.title("Чисельне розв’язання рівняння")
root.geometry("720x520")

tk.Label(root, text="Рівняння: ln(5x - 3) = 0.1x(1 + x)", font=("Arial", 15, "bold")).pack(pady=10)

frm = tk.Frame(root)
frm.pack()
tk.Label(frm, text="Введіть точність ε:", font=("Arial", 12)).pack(side=tk.LEFT, padx=5)
entry_eps = tk.Entry(frm, width=10, font=("Arial", 12))
entry_eps.insert(0, "0.0001")
entry_eps.pack(side=tk.LEFT, padx=5)
tk.Button(frm, text="Обчислити", font=("Arial", 12, "bold"), bg="#DF4EB4", fg="white", command=calculate).pack(side=tk.LEFT, padx=10)

#Таблиця
columns = ("root", "method", "eps", "n", "x", "fx")
table = ttk.Treeview(root, columns=columns, show="headings", height=12)
for col, name in zip(columns, ["Корінь", "Метод", "ε", "Ітерацій", "x", "f(x)"]):
    table.heading(col, text=name)
    table.column(col, width=110, anchor="center")
table.pack(pady=15)

root.mainloop()