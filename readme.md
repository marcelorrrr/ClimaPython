#  Aplicación del Clima en Python 

Esta es una simple aplicación de escritorio construida con Python y Tkinter que permite consultar el clima actual de cualquier ciudad utilizando la API de OpenWeatherMap.

## Características

* Interfaz gráfica simple y limpia.
* Muestra temperatura, sensación térmica, humedad, descripción, velocidad y dirección del viento.
* Convierte datos como timestamps y grados de viento a formatos legibles.
* Código organizado en módulos de lógica e interfaz.

## Instalación y Uso

1.  Clona o descarga este repositorio.
2.  Instala las dependencias necesarias:
    ```bash
    pip install requests
    ```
3.  **Importante**: Abre el archivo `logica_clima.py` y reemplaza el texto `"TU_API_KEY_VA_AQUÍ"` con tu propia API key de [OpenWeatherMap](https://openweathermap.org/).
4.  Ejecuta la aplicación:
    ```bash
    python interfaz_clima.py
    ```

## Construido con

* [Python](https://www.python.org/)
* [Tkinter](https://docs.python.org/3/library/tkinter.html)
* [Requests](https://requests.readthedocs.io/en/latest/)
* [PyInstaller](https://pyinstaller.org/en/stable/) (para la versión .exe)