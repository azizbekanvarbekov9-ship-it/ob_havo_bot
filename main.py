"""Usbu kod har daqiqaning 5-soniyasida Toshkent shahrining ob-havo ma'lumotlarini olish uchun mo'ljallangan."""
import time
import datetime as dt

from scheduler import Scheduler

from functions import get_tashkent_weather

schedule = Scheduler()


schedule.minutely(dt.time(second=5), get_tashkent_weather)
print(schedule)


while True:
    schedule.exec_jobs()
    time.sleep(1)
