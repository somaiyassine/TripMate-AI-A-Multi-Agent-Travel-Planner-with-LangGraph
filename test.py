from tools.travily_tool import travily_search
from tools.flight_tool import   search_flights
from backend import run_travel_agent


#print(search_flights("Plan a 7 days Japan trip from Bangladesh"))

user_input = input("Enter travel request: ")

response = run_travel_agent(
    user_input=user_input,
    thread_id="test_user"
)

print("\nFINAL RESPONSE:\n")
print(response["answer"])
#res = travily_search("Best places to visit in tunisia")
#print(res)
