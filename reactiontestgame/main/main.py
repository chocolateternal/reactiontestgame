import time
import random
from machine import Pin

led = Pin(2, Pin.OUT)
warningled = Pin(41, Pin.OUT)

button = Pin(13, Pin.IN, Pin.PULL_UP)

try:
    warningled.value(1)
    print("Starting test in 3 seconds...")
    time.sleep(3)
    warningled.value(0)
    print("Started")
    time.sleep(random.random() * 5)
    led.value(1)
    start_time = time.ticks_ms()
    while True:
        if button.value() == 0:
            time_elapsed = time.ticks_diff(time.ticks_ms(), start_time)
            print(f"Your reaction time was {time_elapsed} ms! Good job")
            led.value(0)
            break
        else:
            continue
except Exception as e:
    print(e)
