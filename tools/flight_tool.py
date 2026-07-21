import os
import requests
from dotenv import load_dotenv

load_dotenv()

APIKEY = os.getenv("AVIATION_STACK_API_KEY")


def search_flight(query):
    if not APIKEY:
        return "Flight API key is not configured."

    url = "http://api.aviationstack.com/v1/flights"
    params = {
        "access_key": APIKEY,
        "limit": 5,
        "flight_name": query,
    }

    response = requests.get(url, params=params, timeout=10)
    data = response.json()

    flights = []

    if "data" in data:
        for flight in data["data"]:
            flight_date = flight.get("flight_date")
            flight_status = flight.get("flight_status")
            departure_airport = flight.get("departure", {}).get("airport")
            departure_scheduled = flight.get("departure", {}).get("scheduled")
            arrival_airport = flight.get("arrival", {}).get("airport")
            arrival_scheduled = flight.get("arrival", {}).get("scheduled")
            airline_name = flight.get("airline", {}).get("name")
            flight_number = flight.get("flight", {}).get("number")

            flights.append(
                f"""
                Airline: {airline_name}
                Flight: {flight_number}
                Departure: {departure_airport}
                Scheduled: {departure_scheduled}
                Arrival: {arrival_airport}
                Scheduled: {arrival_scheduled}
                Status: {flight_status}
                Date: {flight_date}
                """
            )

    return "\n".join(flights)