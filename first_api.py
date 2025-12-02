import json
import requests

latitude = 48.85  # Paris latitude
longitude = 2.35  # Paris longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
response = requests.get(url)
data = response.json()

print(json.dumps(data, indent=4))

type(data)

data["current"]["temperature_2m"]


######

def get_weather(latitude, longitude):
    response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m")
    data = response.json()
    return data["current"]["temperature_2m"]

paris_temp = get_weather(48.85, 2.35)
london_temp = get_weather(51.51, -0.13)
tokyo_temp = get_weather(35.68, 139.76)
mardin_temp = get_weather(37.31, 40.74)
istanbul_temp = get_weather(41.01, 28.95)

print(f"Paris Temperature: {paris_temp}°C")
print(f"London Temperature: {london_temp}°C")
print(f"Tokyo Temperature: {tokyo_temp}°C")
print(f"Mardin Temperature: {mardin_temp}°C")
print(f"Istanbul Temperature: {istanbul_temp}°C")


