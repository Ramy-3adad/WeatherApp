from datetime import datetime
import json
import requests
import streamlit as st 

st.title("Meteo fait maison")

city = st.text_input("quel temps fait-il a : " )

geo = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1").json()

if not geo.get("results"):
    st.warning(f"Oulach ayaghyoul")
else:
    lat = geo["results"][0]["latitude"]
    lon = geo["results"][0]["longitude"]

    weather = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m").json()
    enculer = weather['current']['temperature_2m']
    no9ch = weather['current']['relative_humidity_2m']

    st.write(f"Il fait : {enculer} °C")
    st.write(f"le taux d'humidite est de : {no9ch} %")

    geocode = {
       "city": city,
       "temperature_c": enculer,
       "humidity_pct": no9ch,
       "time": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

    try:
       with open("historique.json", "r", encoding="utf-8") as f:
        historique = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        historique = []

    historique.append(geocode)

    with open("historique.json", "w", encoding="utf-8") as f:
       json.dump(historique, f, indent=3, ensure_ascii=False)