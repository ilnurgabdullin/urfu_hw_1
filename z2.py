import requests
import os
import key
" в файле key одна строка содержащая переменную API_KEY"

def get():

    API_KEY = key.API_KEY
    
    
    city = input("Введите название города: ").strip()
    
    if not city:
        print("Ошибка: название города не может быть пустым.")
        return
    
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city,
        'appid': API_KEY,
        'units': 'metric',
        'lang': 'ru'       
    }
    
    try:
        response = requests.get(base_url, params=params)
        
        if response.status_code == 200:
            data = response.json()
            

            city_name = data['name']
            temp = data['main']['temp']
            feels_like = data['main']['feels_like']
            humidity = data['main']['humidity']
            pressure = data['main']['pressure']
            weather_desc = data['weather'][0]['description'].capitalize()

            print(f"ПОГОДА В {city_name}")
            print(f"Температура: {temp:.1f}°C")
            print(f"Ощущается как: {feels_like}°C")
            print(f"Описание: {weather_desc}")
            print(f"Влажность: {humidity}%")
            print(f"Давление: {pressure} гПа")
            

        else:
            print(f"Ошибка: сервер вернул код {response.status_code}")
                 
    except Exception as e:
        print(f"ошибка: {e}")


if __name__ == "__main__":
    get()