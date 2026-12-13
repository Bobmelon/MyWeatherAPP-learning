from concurrent.futures import ThreadPoolExecutor
import tkinter as tk
import python_weather
import asyncio
import json
import urllib.request

#window size
windowWidth = 1100
windowHeight = 600
windowX = 400
windowY = 200


#weather logic
def get_location():
    """Guess the current city from your IP address."""
    with urllib.request.urlopen("https://ipinfo.io/json", timeout=10) as response:
        data = json.load(response)
    return f"{data['city']}, {data['region']}"


async def get_weather(city):
    async with python_weather.Client(unit=python_weather.IMPERIAL) as client:
        return await client.get(city)


def fetch():
    """Runs in a background thread so the window doesn't freeze."""
    city = get_location()
    weather = asyncio.run(get_weather(city))
    return city, weather


def check_result():
    if not future.done():
        root.after(100, check_result)  # check again in 0.1 seconds
        return

    try:
        city, weather = future.result()
    except Exception as error:
        label.config(text=f"Couldn't load weather:\n{error}")
        return

    label.config(text=(
        f"{city}\n"
        f"{weather.temperature}°F, {weather.description}\n"
        f"Feels like {weather.feels_like}°F\n"
        f"Humidity: {weather.humidity}%\n"
        f"Wind: {weather.wind_speed} mph"
    ))

def refresh():
    """Start a new weather request in the background."""
    global future
    refresh_button.config(state="disabled")  # prevents repeat clicks
    label.config(text="Loading weather...")
    future = executor.submit(fetch)
    root.after(100, check_result)


def check_result():
    if not future.done():
        root.after(100, check_result)  # check again in 0.1 seconds
        return

    refresh_button.config(state="normal")

    try:
        city, weather = future.result()
    except Exception as error:
        label.config(text=f"Couldn't load weather:\n{error}")
        return

    label.config(text=(
        f"{city}\n"
        f"{weather.temperature}°F, {weather.description}\n"
        f"Feels like {weather.feels_like}°F\n"
        f"Humidity: {weather.humidity}%\n"
        f"Wind: {weather.wind_speed} mph"
    ))

#window initialization
root = tk.Tk()
root.title("WeatherAPP")
root.geometry(f"{windowWidth}x{windowHeight}+{windowX}+{windowY}")#   width x height + X + Y
root.configure(bg='lightgrey')

label = tk.Label(root, text="Loading weather...", font=("Segoe UI", 24))
label.configure(bg='lightgrey')
label.pack(expand=True)

refresh_button = tk.Button(root, text="Refresh", font=("Segoe UI", 14), command=refresh)
refresh_button.pack(side=tk.BOTTOM, anchor='w', padx=10, pady=10)

executor = ThreadPoolExecutor(max_workers=1)
future = executor.submit(fetch)
root.after(100, check_result)

root.mainloop()

