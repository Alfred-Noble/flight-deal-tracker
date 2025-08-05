import requests
from requests.auth import HTTPBasicAuth

class DataManager:
    #This class is responsible for talking to the Google Sheet.
    def __init__(self, url, userid, passid):
        self.url = url
        self.auth = HTTPBasicAuth(username=userid,password=passid)
        self.headers = {
            "Content-Type": "application/json"
        }
        self.mail_list = []

    def update_sheet(self,row_id, new_code):
        update_url_sheet = f"{self.url}/{row_id}"
        new_data_sheet = {
            "price": {
                "iataCode": new_code
            }
        }
        response = requests.put(url=update_url_sheet,auth=self.auth,json=new_data_sheet,headers=self.headers)
        response.raise_for_status()
        print(f"Updated row {row_id} with iata code : {new_code}")

    def get_customer_emails(self):
        update_url_email = f"{self.url}"
        response = requests.get(url=update_url_email,auth=self.auth,headers=self.headers)
        response.raise_for_status()
        print("response : ")
        print(response)
        print("json :")
        data_email = response.json()
        for item in data_email["users"]:
            self.mail_list.append(item["whatIsYourEmail ?"])

        return self.mail_list

        
        