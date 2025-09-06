import requests
def get_weather(city, api_key):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:
        main = data['main']
        weather = data['weather'][0]
        wind = data['wind']

        print(f"\nweather in {city.title()}:\n")
        print(f"🌡️ Temperature: {main['temp']}°C")
        print(f"💧 Humidity: {main['humidity']}%")
        print(f"🌬️ Wind Speed: {wind['speed']}m/s")
        print(f"🌨️ Condition: {weather['description'].title()}")
    else:
        print(f"\n❌ Error: {data.get('message','something went wrong!')}")

if __name__ == "__main__":
    
    print("===Weather App ===")
    city = input("Enter city name:")
    api_key = "af9a41847795e13f4c0bc0c31db1be4b"
    get_weather(city, api_key)