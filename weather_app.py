# Step 1: Load Libraries
import requests
import csv

# Step 2: Load Variables
lat = "28.613939"
lon = "77.209023"
API_KEY = "<replace-with-your-openweather-api-key>"
url = f'https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric'

# Step 3: Get the json value by using url
response = requests.get(url)

# Step 4: Check if the status_code == 200
if response.status_code == 200:
    data = response.json()
        # Extract weather details
    weather_main = data['weather'][0]['main']
    weather_desc = data['weather'][0]['description']
    temp = f"{data['main']['temp']} °C"
    feels_like = f"{data['main']['feels_like']} °C"
    temp_min = f"{data['main']['temp_min']} °C"
    temp_max = f"{data['main']['temp_max']} °C"
    humidity = f"{data['main']['humidity']} %"
    sea_level = f"{data['main'].get('sea_level', 'N/A')} meters"
    wind_speed = f"{data['wind']['speed']} m/s"
    city = data['name']

    # Print weather info
    print("Weather type is", weather_main)
    print("Weather description is", weather_desc)
    print(f"Temperature: {temp}")
    print(f"Temperature Feels Like: {feels_like}")
    print(f"Minimum Temperature: {temp_min}")
    print(f"Maximum Temperature: {temp_max}")
    print(f"Humidity: {humidity}")
    print(f"Sea Level: {sea_level}")
    print(f"Wind Speed: {wind_speed}")
    print(f"City: {city}")

    # Save to CSV
    with open("weather_data.csv", mode = 'w', newline='', encoding = 'utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["City", "Weather Type", "Description", "Temperature(°C)", "Feels Like(°C)", "Min Temp(°C)", "Max Temp(°C)", "Humidity(%)", "Sea Level(meters)", "Wind Speed(m/s)"])
        writer.writerow([city, weather_main, weather_desc, temp, feels_like, temp_min, temp_max, humidity, sea_level, wind_speed])
    print("\nWeather data exported to weather_data.csv")
    # Step 5: If status code != 200 print the message and response of the status code
else:
    print("Failed to retrieve data. Status Code: ", response.status_code)