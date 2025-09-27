import tkinter as tk
from logica_clima import obtener_datos_clima

def buscar_clima():
    ciudad = ciudad_entrada.get()
    datos = obtener_datos_clima(ciudad)

    if datos:
        resultado_temp.config(text=f"Temperatura: {datos['temperatura']}°C (Sensación: {datos['sensacion_termica']}°C)")
        resultado_desc.config(text=f"Descripción: {datos['descripcion'].capitalize()}")
        resultado_humedad.config(text=f"Humedad: {datos['humedad']}%")
        resultado_viento.config(text=f"Viento: {datos['viento_velocidad']} km/h desde el {datos['viento_direccion']}")
        resultado_sol.config(text=f"Amanecer: {datos['salida_sol']} | Atardecer: {datos['puesta_sol']}")
        resultado_sol.config(text=f"Amanecer: {datos['salida_sol']} | Atardecer: {datos['puesta_sol']}")
    else:
        resultado_temp.config(text="Error al buscar la ciudad.")
        resultado_desc.config(text="")
        resultado_humedad.config(text="")
        resultado_viento.config(text="")
        resultado_sol.config(text="")

# --- CONFIGURACIÓN DE LA VENTANA ---
ventana = tk.Tk()
ventana.title("App del Clima")
ventana.geometry("450x550")

# --- WIDGETS ---
etiqueta_titulo = tk.Label(ventana, text="Escribe una ciudad", font=("Helvetica", 16))
ciudad_entrada = tk.Entry(ventana, font=("Helvetica", 14), width=25)
boton_buscar = tk.Button(ventana, text="Buscar Clima", font=("Helvetica", 12), command=buscar_clima)

# Etiquetas para resultados
resultado_temp = tk.Label(ventana, text="", font=("Helvetica", 14))
resultado_desc = tk.Label(ventana, text="", font=("Helvetica", 12))
resultado_humedad = tk.Label(ventana, text="", font=("Helvetica", 12))
resultado_viento = tk.Label(ventana, text="", font=("Helvetica", 12)) 
resultado_sol = tk.Label(ventana, text="", font=("Helvetica", 12))   

# Posicionamiento de los widgets
etiqueta_titulo.pack(pady=10)
ciudad_entrada.pack(pady=5)
boton_buscar.pack(pady=10)
resultado_temp.pack(pady=5)
resultado_desc.pack(pady=5)
resultado_humedad.pack(pady=5)
resultado_viento.pack(pady=5) 
resultado_sol.pack(pady=10)   

ventana.mainloop()