"""Ob-havo ma'lumotlarini olish uchun funksiyalar to'plami"""
import asyncio
import python_weather


async def get_weather_forecast(city: str):
    """Ushbu funksiya berilgan shahar uchun ob-havo ma'lumotlarini oladi"""
    async with python_weather.Client(unit=python_weather.METRIC) as client:
        weather = await client.get(city)

        forecast = []
        for daily in weather.daily_forecasts:
            forecast.append({
                "date": daily.date,
                "lowest_temperature": daily.lowest_temperature,
                "highest_temperature": daily.highest_temperature
            })

        return {
            "location": weather.location,
            "forecast": forecast
        }


def get_tashkent_weather():
    """ushbu funksiya har 15 soniyada bir marta ishga
    tushadi va Toshkent shahrining ob-havo ma'lumotlarini oladi"""
    city_name = "Toshkent"
    weather_data = asyncio.run(get_weather_forecast(city_name))
    print(f"Ob-havo ma'lumotlari uchun shahar: {weather_data}")

    for day in weather_data["forecast"]:
        print(f"City: {city_name}, Date: {day['date']}, Low: {day['lowest_temperature']}°C, High: {day['highest_temperature']}°C")
