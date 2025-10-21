import requests
from datetime import datetime

API_KEY = "99a930bd72dd837da2913adb16b2cf07"
APP_ID = "d14dbcb9"

SHEETY_ENDPOINT = "https://api.sheety.co/495bee945b60f16d5a876dcd6f631538/workoutTrackerFinal/workouts"

def get_exersice_stats(query_text):
    url = "https://trackapi.nutritionix.com/v2/natural/exercise"
    headers = {
        "x-app-id": APP_ID,
        "x-app-key": API_KEY,
        "x-remote-user-id": "0",
        "Content-Type": "application/json"
    }
    body = {
        "query": query_text,
        "gender": "male",
        "weight_kg": 70,
        "height_cm": 179,
        "age": 25
    }

    res = requests.post(url, json=body, headers=headers)
    res.raise_for_status()
    data = res.json()
    return data["exercises"]

def post_row(row: dict):
    body = {
        "workout": row
    }
    res = requests.post(url = SHEETY_ENDPOINT, json=body)
    res.raise_for_status()
    print(res.text)

date_now = datetime.now().strftime("%d/%m/%Y")
time_now = datetime.now().strftime("%X")
query_text = input("Please enter the exersice you did and for how long: ")
exercises = get_exersice_stats(query_text)

for exercise in exercises:
    workout = {
        "date": date_now,
        "time": time_now,
        "exercise": exercise["name"].title(),
        "duration": exercise["duration_min"],
        "calories": exercise["nf_calories"],
    }
    post_row(workout)
















