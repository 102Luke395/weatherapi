import requests
import json

API_KEY = "7c0f1d88bd6fa2fd04045cb68785c2e6"
city = input("Enter city: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"

response = requests.get(url)

data = response.json()
pretty_json = json.dumps(data,indent=4)

print(pretty_json)

if response.status_code == 200:
    weather = data['weather'][0]['description']
    temperature = data['main']['temp']

    print(f"Weather in {city}: {weather}")
    print(f"Temperature: {temperature}°C")
else:
    print("Error in fetching weather data:",data['message'])
