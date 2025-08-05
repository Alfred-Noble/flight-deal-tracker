#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.

import requests
import os
from dotenv import load_dotenv
from requests.auth import HTTPBasicAuth
from pprint import pprint
from flight_search_file import FlightSearch
from data_manager import DataManager
from flight_data import FlightData
from notification_manager import NotificationManager
import time
load_dotenv()

SHEETY_USER = os.getenv("SHEETY_USER")
SHEETY_PASS = os.getenv("SHEETY_PASS")
SHEETY_URL_PRICE = os.getenv("SHEETY_URL_PRICE")
SHEETY_URL_USERS = os.getenv("SHEETY_URL_USERS")
header_sheety = {
    "Content-Type": "application/json"
}

auth_id = HTTPBasicAuth(username=SHEETY_USER,password=SHEETY_PASS)
response_sheets = requests.get(url=SHEETY_URL_PRICE,headers=header_sheety,auth=auth_id)
response_users = requests.get(url=SHEETY_URL_USERS,headers=header_sheety,auth=auth_id)
print(response_sheets)
sheet_json = response_sheets.json()
user_json = response_users.json()
# print(sheet_json)
user_data = user_json["users"]
sheet_data = sheet_json["prices"]
data_manager_obj_user = DataManager(url=SHEETY_URL_USERS, userid=SHEETY_USER,passid=SHEETY_PASS)
user_data_json = data_manager_obj_user.get_customer_emails()
print(user_data_json)
flight_search_obj = FlightSearch()
data_manager_obj = DataManager(url=SHEETY_URL_PRICE,userid= SHEETY_USER,passid = SHEETY_PASS)
notification_manager = NotificationManager()
for row in sheet_data:
    city = row["city"]
    row_id = row["id"]

    # If iataCode is missing, update it
    if not row["iataCode"]:
        iata_code_updated = flight_search_obj.get_iata_code(city_name=city)
        if iata_code_updated:
            data_manager_obj.update_sheet(row_id=row_id, new_code=iata_code_updated)
            row["iataCode"] = iata_code_updated  # Update local copy
        else:
            print(f"Skipping {city}, no IATA code found.")
            continue

    # Now fetch flights
    data_flights = flight_search_obj.get_flight_offers(city_code=row["iataCode"],non_stop="true")
    if not data_flights:
        data_flights = flight_search_obj.get_flight_offers(city_code=row["iataCode"],non_stop="false")
        continue

    # Process cheapest flight
    flight_data_obj = FlightData()
    flight_data_obj.find_cheapest_flight(data=data_flights)

    # Check price safely
    if flight_data_obj.price is not None and flight_data_obj.price < row["lowestPrice"]:
        for r_mail in user_data_json:    
            notification_manager.send_mail(r_email=r_mail,message_part=f"Low price alert! Only INR {flight_data_obj.price} to fly from {flight_data_obj.departure_airport_code} to {flight_data_obj.arrival_airport_code}. Dates: {flight_data_obj.departure_time} to {flight_data_obj.arrival_time}")
    time.sleep(2)


         