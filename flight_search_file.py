import requests
import os
from dotenv import load_dotenv
from datetime import datetime,timedelta
load_dotenv()

class FlightSearch:
    #This class is responsible for talking to the Flight Search API.
    def __init__(self):
        self._api_key = os.getenv("AMADEUS_API_KEY")
        self._api_secret = os.getenv("AMADEUS_API_SECRET")
        self._token = self._get_new_token()
        self.today = datetime.today()
  
    def _get_new_token(self):
        TOKEN_ENDPOINT = os.getenv("AMADEUS_TOKEN_ENDPOINT")
        header = {
            'Content-Type': 'application/x-www-form-urlencoded'
        }
        body = {
            'grant_type': 'client_credentials',
            'client_id': self._api_key,
            'client_secret': self._api_secret
        }
        response = requests.post(url=TOKEN_ENDPOINT,headers=header,data=body)
        token_data = response.json()
        print(token_data)
        return token_data["access_token"]
    
    def get_iata_code(self, city_name: str):
        base_url = os.getenv("AMADEUS_IATA_URL")
        header = {
            'Authorization': f"Bearer {self._token}"
        }
        params = {
            'keyword': city_name,
            'max': '2',
            'include': 'AIRPORTS'
        }
        response = requests.get(url=base_url,headers=header,params=params)
        response.raise_for_status()
        name_data = response.json()

        try:
            return name_data["data"][0]["iataCode"]
        except (IndexError,KeyError):
            print(f"No IATA Code found for city: {city_name}")
            return None
        
    def get_flight_offers(self,city_code: str,non_stop: str):
        base_url = os.getenv("AMADEUS_FLIGHT_ENDPOINT")
        params = {
            'originLocationCode': 'DEL',
            'destinationLocationCode': city_code,
            'departureDate': (self.today + timedelta(days=1)).strftime("%Y-%m-%d"),
            'returnDate': (self.today + timedelta(days=(6*30))).strftime("%Y-%m-%d"),
            'adults': 1,
            'nonStop': non_stop,
            'currencyCode': "INR",
            'max': 10
        }
        header = {
            'Authorization': f"Bearer {self._token}"
        }
        response = requests.get(url=base_url,params=params,headers=header)
        response.raise_for_status()
        response_json = response.json()
        return response_json["data"]
            
                    