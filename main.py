# To run and test the code you need to update 4 places:
# 1. Change MY_EMAIL/MY_PASSWORD to your own details.
# 2. Go to your email provider and make it allow less secure apps.
# 3. Update the SMTP ADDRESS to match your email provider.
# 4. Update birthdays.csv to contain today's month and day.
# See the solution video in the 100 Days of Python Course for explainations.


import os
import requests
from twilio.rest import Client

OWM_Endpoint = "https://api.openweathermap.org/data/2.5/forecast"
account_sid = os.environ["ACCOUNT_SID"]
auth_token = os.environ["AUTH_TOKEN"]
from_number = "+17372508034"
api_key = os.environ["OWM_API_KEY"]
PHONE_NUMBER = os.environ["PHONE_NUMBER"]

parameters = {
    "lat": float(os.environ["LATITUDE"]),
    "lon": float(os.environ["LONGITUDE"]),
    "appid": api_key,
    "cnt": 4
}

response = requests.get(
    url=OWM_Endpoint,
    params=parameters,
    timeout=30
)
response.raise_for_status()
data = response.json()

will_rain = False
for hourly_forecast in data["list"]:
    condition = hourly_forecast["weather"][0]["id"]
    if int(condition) < 700:
        will_rain = True

if will_rain:
    client = Client(account_sid, auth_token)

    message = client.messages.create(
        from_=f"whatsapp:{from_number}",
        to=f"whatsapp:{PHONE_NUMBER}",
        content_sid="HX8dc9eea84231541b091557c47cc2a342"
    )
     print(message.status)
else:
    print("Not raining")
