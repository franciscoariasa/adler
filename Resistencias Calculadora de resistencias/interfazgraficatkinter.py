import tkinter as tk
from tkinter import messagebox

# --- LÓGICA DE CÁLCULO ---
colores_lista = ["negro", "marrón", "rojo", "naranja", "amarillo", "verde", "azul", "violeta", "gris", "blanco"]
colores_valores = {c: i for i, c in enumerate(colores_lista)}
multiplicadores = {
    "negro": 1, "marrón": 10, "rojo": 100, "naranja": 1000, "amarillo": 10000,
    "verde": 100000, "azul": 1000000, "dorado": 0.1, "plateado": 0.01
}

def calcular_a_ohmios():
    try:
        v1 = colores_valores[combo1.get().lower()]
        v2 = colores_valores[combo2.get().lower()]
        m = multiplicadores[combo3.get().lower()]
        resultado = (v1 * 10 + v2) * m
        label_res.config(text=f"Resultado: {resultado} Ω", fg="blue")
    except Exception:
        messagebox.showerror("Error", "Selecciona colores válidos")

def calcular_a_colores():
    try:
        val = int(entry_ohm.get())
        if val < 10: 
            messagebox.showwarning("Aviso", "Usa valores >= 10 para este ejemplo")
            return
        s_val = str(val)
        b1 = colores_lista[int(s_val[0])]
        b2 = colores_lista[int(s_val[1])]
        exp = len(s_val) - 2
        m = colores_lista[exp]
        label_col_res.config(text=f"Colores: {b1}, {b2}, {m}", fg="green")
    except:
        messagebox.showerror("Error", "Ingresa un número entero válido")

# --- INTERFAZ GRÁFICA ---
root = tk.Tk()
root.title("Calculadora de Resistencias")
root.geometry("400x400")

# Sección Colores -> Ohmios
tk.Label(root, text="Colores a Ohmios", font=('Arial', 12, 'bold')).pack(pady=5)
combo1 = tk.Entry(root) # Para simplificar usamos Entry, pero puedes usar OptionMenu
combo1.insert(0, "marrón")
combo1.pack()
combo2 = tk.Entry(root)
combo2.insert(0, "negro")
combo2.pack()
combo3 = tk.Entry(root)
combo3.insert(0, "rojo")
combo3.pack()

tk.Button(root, text="Calcular Ω", command=calcular_a_ohmios).pack(pady=5)
label_res = tk.Label(root, text="Resultado: -", font=('Arial', 10, 'bold'))
label_res.pack()

tk.Canvas(root, height=2, bg="gray", highlightthickness=0).pack(fill="x", pady=10)

# Sección Ohmios -> Colores
tk.Label(root, text="Ohmios a Colores", font=('Arial', 12, 'bold')).pack(pady=5)
entry_ohm = tk.Entry(root)
entry_ohm.pack()
tk.Button(root, text="Convertir a Colores", command=calcular_a_colores).pack(pady=5)
label_col_res = tk.Label(root, text="Colores: -", font=('Arial', 10, 'bold'))
label_col_res.pack()

root.mainloop()
