import requests

city = input("Enter the city name: ")

url = f"http://wttr.in/{city}?format=3"

response = requests.get(url)

if response.status_code == 200:
    print(response.text)
else:
    print("Error fetching weather data.")