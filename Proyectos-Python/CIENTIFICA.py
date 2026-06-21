import tkinter as tk
from tkinter import messagebox
import math

class CalculadoraCientifica:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Calculadora Científica")
        self.ventana.geometry("400x600")
        self.ventana.configure(bg="#2c3e50")

        # Pantalla de visualización
        self.pantalla = tk.Entry(ventana, font=("Arial", 24), borderwidth=5, relief="flat", justify="right")
        self.pantalla.grid(row=0, column=0, columnspan=4, padx=10, pady=20, sticky="nsew")

        # Definición de los botones (Texto, Fila, Columna)
        botones = [
            ('sin', 1, 0), ('cos', 1, 1), ('tan', 1, 2), ('log', 1, 3),
            ('√', 2, 0), ('x²', 2, 1), ('π', 2, 2), ('/', 2, 3),
            ('7', 3, 0), ('8', 3, 1), ('9', 3, 2), ('*', 3, 3),
            ('4', 4, 0), ('5', 4, 1), ('6', 4, 2), ('-', 4, 3),
            ('1', 5, 0), ('2', 5, 1), ('3', 5, 2), ('+', 5, 3),
            ('C', 6, 0), ('0', 6, 1), ('.', 6, 2), ('=', 6, 3)
        ]

        # Crear y colocar botones
        for (texto, fila, col) in botones:
            self.crear_boton(texto, fila, col)

        # Configurar pesos de filas y columnas para que se expandan
        for i in range(7):
            self.ventana.grid_rowconfigure(i, weight=1)
        for i in range(4):
            self.ventana.grid_columnconfigure(i, weight=1)

    def crear_boton(self, texto, fila, col):
        # Estilo de los botones
        color_fondo = "#34495e"
        if texto in ['=', '+', '-', '*', '/', 'C']: color_fondo = "#0a375c"
        if texto in ['sin', 'cos', 'tan', 'log', '√', 'x²', 'π']: color_fondo = "#7f8c8d"

        boton = tk.Button(self.ventana, text=texto, font=("Arial", 14, "bold"),
                          bg=color_fondo, fg="white", relief="flat",
                          command=lambda: self.al_hacer_clic(texto))
        boton.grid(row=fila, column=col, sticky="nsew", padx=2, pady=2)

    def al_hacer_clic(self, tecla):
        actual = self.pantalla.get()

        if tecla == "=":
            try:
                # eval() resuelve operaciones normales (+, -, *, /)
                resultado = eval(actual)
                self.pantalla.delete(0, tk.END)
                self.pantalla.insert(tk.END, str(resultado))
            except Exception:
                messagebox.showerror("Error", "Operación inválida")
        
        elif tecla == "C":
            self.pantalla.delete(0, tk.END)
        
        elif tecla == "π":
            self.pantalla.insert(tk.END, str(round(math.pi, 6)))
            
        elif tecla == "x²":
            try:
                val = float(actual)
                self.pantalla.delete(0, tk.END)
                self.pantalla.insert(tk.END, str(val**2))
            except: pass

        elif tecla == "√":
            try:
                val = float(actual)
                self.pantalla.delete(0, tk.END)
                self.pantalla.insert(tk.END, str(math.sqrt(val)))
            except: pass

        elif tecla in ['sin', 'cos', 'tan', 'log']:
            self.calcular_trig(tecla, actual)

        else:
            self.pantalla.insert(tk.END, tecla)

    def calcular_trig(self, func, actual):
        try:
            val = float(actual)
            if func == 'sin': res = math.sin(math.radians(val))
            elif func == 'cos': res = math.cos(math.radians(val))
            elif func == 'tan': res = math.tan(math.radians(val))
            elif func == 'log': res = math.log10(val)
            
            self.pantalla.delete(0, tk.END)
            self.pantalla.insert(tk.END, str(round(res, 8)))
        except:
            messagebox.showerror("Error", "Entrada no válida")

# Iniciar la aplicación
if __name__ == "__main__":
    raiz = tk.Tk()
    mi_calc = CalculadoraCientifica(raiz)
    raiz.mainloop()