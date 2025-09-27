import requests
    
API_KEY = "6b7b143abe18118e20987b4736b71ab3"
URL_BASE = "http://api.openweathermap.org/data/2.5/weather"

ciudad = input("Por favor, ingresa el nombre de una ciudad: ")

url_final = f"{URL_BASE}?q={ciudad}&appid={API_KEY}&units=metric&lang=es"

try:
    respuesta = requests.get(url_final)
    respuesta.raise_for_status() # Lanza un error si la petición falló (ej: 404, 500)

    # Convertir la respuesta (que está en formato JSON) a un diccionario de Python
    datos_clima = respuesta.json()

    # Extraer y mostrar la información que nos interesa
    # (imprimir `datos_clima` para ver toda la información que devuelve)
    temperatura = datos_clima["main"]["temp"]
    descripcion = datos_clima["weather"][0]["description"]
    humedad = datos_clima["main"]["humidity"]

    print("\n--- Clima Actual ---")
    print(f"Ciudad: {ciudad.capitalize()}")
    print(f"Temperatura: {temperatura}°C")
    print(f"Descripción: {descripcion.capitalize()}")
    print(f"Humedad: {humedad}%")
    print("--------------------")

except requests.exceptions.HTTPError as errh:
    if respuesta.status_code == 404:
        print(f"Error: No se pudo encontrar la ciudad '{ciudad}'. Por favor, verifica el nombre.")
    else:
        print(f"Error HTTP: {errh}")
except requests.exceptions.RequestException as err:
    print(f"Error de conexión: {err}")
except KeyError:
    print("Error: No se pudo procesar la respuesta del servidor. Intenta de nuevo más tarde.")