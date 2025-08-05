class FlightData:
    def __init__(self):
        self.price = None
        self.departure_airport_code = None
        self.departure_time = None
        self.arrival_airport_code = None
        self.arrival_time = None
        self.stops = None

    def find_cheapest_flight(self, data: list):
        if not data:
            print("No Direct Flights Found.")
            self.price = None
            return False

        cheapest_price = float(data[0]["price"]["total"])
        cheapest_index = 0
        for i, item in enumerate(data):
            price = float(item["price"]["total"])
            if price < cheapest_price:
                cheapest_price = price
                cheapest_index = i

        flight = data[cheapest_index]
        self.price = cheapest_price
        self.departure_airport_code = flight["itineraries"][0]["segments"][0]["departure"]["iataCode"]
        self.departure_time = flight["itineraries"][0]["segments"][0]["departure"]["at"]
        self.arrival_airport_code = flight["itineraries"][0]["segments"][0]["arrival"]["iataCode"]
        self.arrival_time = flight["itineraries"][0]["segments"][0]["arrival"]["at"]
        self.stops = len(flight["itineraries"])

        return True
