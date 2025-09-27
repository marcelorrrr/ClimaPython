from logica_clima import obtener_datos_clima

# La función ahora necesita recibir los widgets que va a modificar
def accion_buscar(entrada_widget, temp_label, desc_label, humedad_label):
    ciudad = entrada_widget.get()
    datos = obtener_datos_clima(ciudad)

    if datos:
        temp_label.config(text=f"Temperatura: {datos['temperatura']}°C")
        desc_label.config(text=f"Descripción: {datos['descripcion'].capitalize()}")
        humedad_label.config(text=f"Humedad: {datos['humedad']}%")
    else:
        temp_label.config(text="Error al buscar la ciudad.")
        desc_label.config(text="")
        humedad_label.config(text="")