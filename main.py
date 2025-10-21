import requests
from datetime import datetime
import os

API_KEY = os.environ.get('API_KEY')
APP_ID = os.environ.get('APP_ID')

SHEETY_ENDPOINT = os.environ.get('SHEETY_ENDPOINT')
SHEETY_TOKEN = os.environ.get('SHEETY_TOKEN')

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
    headers = {
        "Authorization": f"Bearer {SHEETY_TOKEN}",
    }

    res = requests.post(url = SHEETY_ENDPOINT, json=body, headers=headers)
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
















