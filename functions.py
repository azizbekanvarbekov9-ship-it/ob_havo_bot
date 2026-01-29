"""
Ushbu modul OpenWeatherMap API orqali 3 kunlik ob-havo ma'lumotlarini olish va formatlash uchun funksiyalarni o'z ichiga oladi.
"""
import asyncio
from datetime import datetime, timedelta

import aiohttp
import telebot

API_KEY = "79c120c481aac4f0c994f4bc121b5cc8"

telebot = telebot.TeleBot("6261639033:AAHibS6ECMdwR2bqPCpCY_9dNJ2iE9kLDIU")


def weather_text(condition: str) -> str:
    """Ob-havo holatiga mos emoji qaytaradi."""
    condition = condition.lower()
    if "clear" in condition or "sun" in condition:
        return "☀️ Quyoshli"
    if "cloud" in condition:
        return "⛅ Bulutli"
    if "rain" in condition:
        return "🌧 Yomg‘ir"
    if "snow" in condition:
        return "❄️ Qor"
    return "🌥 O‘zgaruvchan"


async def get_owm_weather(city: str):
    """OpenWeatherMap API orqali ob-havo ma'lumotlarini oladi."""
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&units=metric&appid={API_KEY}"
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            data = await resp.json()
            return data


def format_owm_forecast(data):
    """OpenWeatherMap API dan olingan ma'lumotlarni formatlaydi."""
    msg = "🌤 3 KUNLIK OB-HAVO MA’LUMOTI\n\n"
    msg += f"📍 {data['city']['name']}\n\n"

    today = datetime.now().date()
    days_name = ["Bugun", "Ertaga", "Indinga"]

    for i in range(3):
        day_date = today + timedelta(days=i)
        forecast = next((f for f in data['list'] if datetime.fromtimestamp(f['dt']).date() == day_date and datetime.fromtimestamp(f['dt']).hour == 12), None)
        if not forecast:
            forecast = next((f for f in data['list'] if datetime.fromtimestamp(f['dt']).date() == day_date), None)

        if forecast:
            weather = forecast['weather'][0]['main']
            temp_max = round(forecast['main']['temp_max'])
            temp_min = round(forecast['main']['temp_min'])
            wind = round(forecast['wind']['speed'])
            rain = round(forecast.get('pop', 0) * 100)

            emoji = weather_text(weather)
            msg += f"📅 {days_name[i]}:\n\n"
            msg += f"{emoji}\n"
            msg += f"🌡 +{temp_max}°C / +{temp_min}°C\n"
            msg += f"💨 Shamol: {wind} m/s\n"
            msg += f"🌧 Yog‘ingarchilik ehtimoli: {rain}%\n\n"

    return msg


def get_tashkent_weather():
    """Toshkent shahrining ob-havo ma'lumotlarini olish va konsolga chiqarish."""
    city_name = "Toshkent"
    data = asyncio.run(get_owm_weather(city_name))
    message = format_owm_forecast(data)

    telebot.send_message(-1003130885017, message)
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Ob-havo:\n{message}")
