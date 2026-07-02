import os
import json
from dotenv import load_dotenv
from delta_rest_client import DeltaRestClient

load_dotenv()

client = DeltaRestClient(
    base_url="https://api.india.delta.exchange",
    api_key=os.getenv("DELTA_API_KEY"),
    api_secret=os.getenv("DELTA_API_SECRET")
)

print("Testing get_margined_position()...\n")

try:
    data = client.get_margined_position()
    print(json.dumps(data, indent=4))
except Exception as e:
    print(type(e).__name__)
    print(e)