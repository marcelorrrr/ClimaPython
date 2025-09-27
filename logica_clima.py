import requests
from datetime import datetime

API_KEY = "TU_API_KEY_VA_AQUÍ"
URL_BASE = "http://api.openweathermap.org/data/2.5/weather"

def convertir_timestamp(ts):
    return datetime.fromtimestamp(ts).strftime('%H:%M:%S')

# --- NUEVA FUNCIÓN TRADUCTORA ---
def grados_a_direccion(grados):
    """Convierte grados meteorológicos a un punto cardinal (N, NE, E, etc.)."""
    direcciones = ["Norte", "Noreste", "Este", "Sureste", "Sur", "Suroeste", "Oeste", "Noroeste"]
    # Cada sector es 360 / 8 = 45 grados.
    # Calculamos el índice en la lista de direcciones.
    indice = round(grados / 45) % 8
    return direcciones[indice]

def obtener_datos_clima(ciudad):
    url_final = f"{URL_BASE}?q={ciudad}&appid={API_KEY}&units=metric&lang=es"

    try:
        respuesta = requests.get(url_final)
        respuesta.raise_for_status()
        datos_clima = respuesta.json()

        velocidad_viento_kmh = round(datos_clima["wind"]["speed"] * 3.6, 2)
        # Obtenemos los grados y los traducimos con nuestra nueva función.
        direccion_viento = grados_a_direccion(datos_clima["wind"]["deg"])

        info_procesada = {
            "temperatura": datos_clima["main"]["temp"],
            "sensacion_termica": datos_clima["main"]["feels_like"],
            "humedad": datos_clima["main"]["humidity"],
            "descripcion": datos_clima["weather"][0]["description"],
            "viento_velocidad": velocidad_viento_kmh,
            "viento_direccion": direccion_viento, # <--- DATO NUEVO
            "salida_sol": convertir_timestamp(datos_clima["sys"]["sunrise"]),
            "puesta_sol": convertir_timestamp(datos_clima["sys"]["sunset"])
        }
        return info_procesada

    except (requests.exceptions.RequestException, KeyError):
        return None