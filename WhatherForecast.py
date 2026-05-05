import requests

API_KEY = "Debe poner el api de open whather"
ciudad = "Ibague,CO"

url = f"https://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={API_KEY}&units=metric"

respuesta = requests.get(url)
datos = respuesta.json()

if respuesta.status_code == 200:
    clima = datos["weather"][0]["main"]
    temperatura = datos["main"]["temp"]

    print(f"Clima: {clima}")
    print(f"Temperatura: {temperatura}°C")

    if clima.lower() == "rain":
        print("No salgas ☔")
    else:
        print("Puedes salir 💪")

else:
    print("Error:", datos)