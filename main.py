import requests
from datetime import datetime
from requests.auth import HTTPBasicAuth
import os


APP_ID = os.environ.get("APP_ID")
API_KEY = os.environ.get("API_KEY")

GENDER = "female"
AGE = 25
WEIGHT = 59
HEIGHT = 164

exercise_endpoint = "https://app.100daysofpython.dev/v1/nutrition/natural/exercise"
sheet_endpoint = os.environ.get("SHEET_ENDPOINT")
basic = HTTPBasicAuth(sheety_username= os.environ.get("SHEETY_USERNAME"),
                      sheety_password= os.environ.get("SHEETY_PASSWORD"))

headers = {
    "x-app-id": APP_ID,
    "x-app-key": API_KEY,
}

parameters = {
    "query": input("Tell me which exercises you did? "),
    "weight_kg": WEIGHT,
    "height_cm": HEIGHT,
    "age": AGE,
    "gender": GENDER,
}

response = requests.post(url=exercise_endpoint,json=parameters, headers=headers)
data = response.json()


now = datetime.now()


sheet_params = {
    "workout": {
	    "date": now.strftime("%d/%m/%Y"),
	    "time": now.strftime("%X"),
        "exercise": (data["exercises"][0]["name"]).title(),
        "duration": data["exercises"][0]["duration_min"],
        "calories": data["exercises"][0]["nf_calories"],
  }
}

sheet_response = requests.post(url=sheet_endpoint, json=sheet_params, auth=basic)
print(sheet_response.text)



# bnVsbDpudWxs header, only gonna need this if we're doing bearer auth
