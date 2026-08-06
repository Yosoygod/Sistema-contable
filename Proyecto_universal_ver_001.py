import tkinter as tk
from tkinter import messagebox

cart = {
    "Comunes": 0,
    "Especiales": 0,
    "Epicos": 0,
    "Legendarios": 0,
    "Campeones": 0
}

Cartas_Comunes = ["Esqueletos", 
                  "Espiritu de fuego",
                  "Espiritu electrico",
                  "Espiritu de hielo",
                  "Duendes",
                  "Duendes con lanzas",
                  "Bombardero",
                  "Murcielagos",
                  "descarga",
                  "Bola de nieve",
                  "Berserker",
                  "caballero",
                  "Arqueras",
                  "Esbirros",
                  "Flechas",
                  "Cañon",
                  "Paquete real",
                  "Dragones esqueletos",
                  "Mortero",
                  "Torre tesla",
                  "Barbaros",
                  "Horda de Esbirros",
                  "Pillos",
                  "Gigante noble",
                  "Barbaros de elite"]

#¿agregar?:

#fin de agregacion.

objetos_magicos_Comodines = ["Comodines Comunes",
                             "Comodines Especiales",
                             "Comodines Epicos",
                             "Comodines Legendarios",
                             "Comodines Campeones"]

objetos_magicos_Libros_magicos = ["Libros Comunes",
                                  "Libros Especiales",
                                  "Libros Epicos",
                                  "Libros Legendarios",
                                  "libro de libros"]

#elixir?

Max_elixir = 10

#fin elixir

max_power = 1248 + 325 # 1573
min_power = 1
max_level = 15
min_level = 1

def mostrar_cartas():
    lista.delete(0, tk.END)
    for producto, cantidad in cart.items():
        lista.insert(tk.END, f"{producto}: {cantidad}")

def agregar_producto():
    producto = entry_producto.get().strip()
    try:
        cantidad = int(entry_cantidad.get())
        if producto in cart:
            messagebox.showwarning("Error", "Este producto ya existe en el inventario.")
        else:
            cart[producto] = cantidad
            messagebox.showinfo("Éxito", "Producto agregado correctamente.")
            mostrar_cartas()
    except ValueError:
        messagebox.showerror("Error", "Cantidad inválida.")

def vender_producto():
    producto = entry_producto.get().strip()
    try:
        cantidad = int(entry_cantidad.get())
        if producto in cart:
            if cantidad <= cart[producto]:
                cart[producto] -= cantidad
                messagebox.showinfo("Éxito", f"Se vendió {cantidad} de {producto}.")
                mostrar_cartas()
            else:
                messagebox.showwarning("Stock insuficiente", "No hay suficiente stock.")
        else:
            messagebox.showerror("Error", "El producto no existe.")
    except ValueError:
        messagebox.showerror("Error", "Ingrese una cantidad válida.")

def crear_carta():
    try:
        poder = int(entry_poder.get())
        nivel = int(entry_nivel.get())

        if nivel > max_level:
            messagebox.showerror("Error", f"No se puede superar el nivel {max_level}.")
        elif nivel < min_level:
            messagebox.showerror("Error", f"El nivel es demasiado bajo. El minimo es: {min_level}.")
        elif poder > max_power:
            messagebox.showerror("Error", f"No puedes superar los {max_power} de poder.")
        elif poder < min_power:
            messagebox.showerror("Error",f"El poder es demasiado bajo. El minimo es: {min_power}.")
        else:
            messagebox.showinfo("Carta creada", f"Se creó con {poder} de poder y nivel: {nivel}.")
    except ValueError:
        messagebox.showerror("Error", "Poder y nivel deben ser números enteros.")

# informacion adicional = muetra el nivel maximo y el poder maximo (tambien incluye lo contrario) que lo puede tener el usuario.

def informacion_adicional():
    messagebox.showinfo(
        "Información adicional",
        f"El nivel máximo es: {max_level}, el mínimo es: {min_level}\n"
        f"El poder máximo es: {max_power}, el mínimo es: {min_power}.\n \n"
        f"Existen cartas comunes y son: {Cartas_Comunes}."
    )

# Calidad de cartas = muestra los comodines y objetos magicos que tiene el usuario.

def Calidad_de_cartas():
    texto = "Tienes los siguientes comodines:\n"
    for comodin in objetos_magicos_Comodines:
        texto += f" - {comodin}\n"

    texto += "\nY los siguientes libros mágicos:\n"
    for libro in objetos_magicos_Libros_magicos:
        texto += f" - {libro}\n"

    messagebox.showinfo("Calidad de cartas", texto)

python = "Es"

#fin de organisacion

#cubo magico

import random

def cubo_de_la_suerte():
    mensaje = "¡cubo! \n"
    # Calculamos un valor "aleatorio" entre 0 y 2.
    energia = random.random()

    # Determinamos el tipo de premio basado en energia.
    if energia < 0.5:
        tipo = "Comodín"
        lista = objetos_magicos_Comodines
        mensaje += "Un cubo de 3 estrellas... parece que atraerá algun Comodín.\n"
    elif energia < 0.85:
        tipo = "Libro mágico"
        lista = objetos_magicos_Libros_magicos[:-1]
        mensaje += "Un cubo de  4 estrellas indica que podría salir algun Libro mágico.\n"
    else:
        tipo = "Raro"
        lista = [objetos_magicos_Libros_magicos[-1]]
        mensaje += "Un cubo de 5 estrellas. ¡Algo raro va a salir!... \n"

    # Elegimos un objeto usando random.random() y el tamaño de la lista.
    indice = int(random.random() * len(lista))
    premio = lista[indice]

    mensaje += f"\n !{premio}!"
    messagebox.showinfo("Cubo de la Suerte", mensaje)

#fin cubo magico.

# Sistema de nivel (en desarrollo)
# Aquí puedes agregar fórmulas o cálculos que afecten al nivel o poder
# Por ahora, no se hace ningún cambio
# ---------------- Sistema de nivel progresivo ----------------

nivel_actual = 1
cartas_acumuladas = 0
max_level = 15  # sigue siendo el máximo

def cartas_para_subir(nivel):
    """Calcula cuántas cartas se necesitan para el siguiente nivel."""
    return 2 ** (nivel - 1)

def subir_nivel_progresivo(cantidad_cartas):
    """
    Añade cartas al progreso y sube de nivel si se alcanza el requisito.
    Retorna el estado actual (nivel, progreso).
    """
    global nivel_actual, cartas_acumuladas

    if nivel_actual >= max_level:
        messagebox.showinfo("Nivel máximo alcanzado", f"Ya estás en el nivel {max_level} ")
        return nivel_actual, cartas_acumuladas

    cartas_acumuladas += cantidad_cartas
    requerido = cartas_para_subir(nivel_actual)

    if cartas_acumuladas >= requerido:
        cartas_acumuladas -= requerido
        nivel_actual += 1
        if nivel_actual >= max_level:
            nivel_actual = max_level
            messagebox.showinfo("¡Máximo nivel!", f"¡Has alcanzado el nivel {max_level}! ")
        else:
            messagebox.showinfo("Subida de nivel", f"¡Subiste al nivel {nivel_actual}! \n"
                                                    f"Se necesitan {cartas_para_subir(nivel_actual)} cartas para el próximo nivel.")
    else:
        faltan = requerido - cartas_acumuladas
        messagebox.showinfo("Progreso", f"Tienes {cartas_acumuladas}/{requerido} cartas.\n"
                                        f"Te faltan {faltan} cartas para subir al nivel {nivel_actual + 1}.")
    return nivel_actual, cartas_acumuladas

def agregar_cartas_experiencia():
    """Permite al usuario añadir cartas al progreso."""
    try:
        cantidad = int(entry_cantidad.get())
        if cantidad <= 0:
            messagebox.showerror("Error", "Debe ingresar una cantidad positiva.")
            return
        subir_nivel_progresivo(cantidad)
    except ValueError:
        messagebox.showerror("Error", "Ingrese un número válido.")

# -------------------------- Fin -----------------------------------

ventana = tk.Tk()
ventana.title("Gestión de Inventario de Cartas")
ventana.geometry("550x650")
ventana.config(bg="#caced8")

tk.Label(ventana, text="Cartas:").grid(row=0, column=0)
entry_producto = tk.Entry(ventana)
entry_producto.grid(row=1, column=0)

tk.Label(ventana, text="Cantidad:").grid(row=2, column=0)
entry_cantidad = tk.Entry(ventana)
entry_cantidad.grid(row=3, column=0)

tk.Label(ventana, text="Poder: ").grid(row=6, column=0)
entry_poder = tk.Entry(ventana)
entry_poder.grid(row=7, column=0)

tk.Label(ventana, text="Nivel: ").grid(row=8, column=0)
entry_nivel = tk.Entry(ventana)
entry_nivel.grid(row=9, column=0)

tk.Label(ventana, text="producto:", bg="#c2a7e0", fg="#2cb48b", font=("Arial")).grid(row=0, column=1)

tk.Button(ventana, text="Mostrar inventario", command=mostrar_cartas, bg="#892c82", fg="#ffffff").grid(pady=5)
tk.Button(ventana, text="Agregar Cartas", command=agregar_producto, bg="#435486", fg="#ffffff").grid(pady=5)
tk.Button(ventana, text="Vender cartas", command=vender_producto, bg="#5c0c01", fg="#ffffff").grid(pady=5)
tk.Button(ventana, text="Crear carta", command=crear_carta, bg="#029ba5", fg="#ffffff").grid(pady=5)
tk.Button(ventana, text="Información", command=informacion_adicional, bg="#7ca595", fg="#ffffff").grid(pady=5)
tk.Button(ventana, text="Calidad", command=Calidad_de_cartas, bg="#641d5e", fg="#ffffff").grid(pady=5)
tk.Button(ventana, text="Cubo de la suerte", command= cubo_de_la_suerte, bg="#ffd700", fg="#ffffff").grid(pady=5)
tk.Button(ventana, text="Añadir cartas (XP)", command=agregar_cartas_experiencia, bg="#2b7a2b", fg="#ffffff").grid(pady=5)

lista = tk.Listbox(ventana, width=40, height=10, bg="#41bbab", fg="#ffffff")
lista.grid(row=10, column=0, columnspan=2, pady=10)

mostrar_cartas()
ventana.mainloop()
