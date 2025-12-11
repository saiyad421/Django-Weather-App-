from django.shortcuts import render

# Create your views here.
import requests
from django.shortcuts import render

def home(request):
    weather_data = None

    if 'city' in request.GET:
        city = request.GET.get('city')

        api_key = "a9eb68f3206dca64e41aacf395a74ca6"   # OpenWeatherMap se API key
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        response = requests.get(url)
        weather_data = response.json()

    return render(request, "home.html", {"weather": weather_data})

