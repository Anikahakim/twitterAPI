# pip install xdk
from xdk import Client
import os
import requests

BEARER_TOKEN = 'AAAAAAAAAAAAAAAAAAAAABzC%2BAEAAAAAzQsrsIhEp%2BUm9%2FzjSEa6rNXAGJc%3DXxc6V06NEaOzHbRlyeFxRBq5ApAAOeEOtEOLIQZXrqD01YfTRy'
headers = {'Authorization': f'Bearer {BEARER_TOKEN}'}

url = 'https://api.twitter.com/2/tweets/search/recent'
params = {'query': 'python', 'max_results': 10}

r = requests.get(url, headers=headers, params=params)
print(r.json())
# AUTH_URL = 'https://twitter.com/i/oauth2/authorize'

# auth_response = requests.post(AUTH_URL, {
# 'grant_type': 'client_credentials',
# 'client_id': os.environ.get('TWITTER_CLIENT_ID'),
# 'client_secret': os.environ.get('TWITTER_CLIENT_SECRET'),
# })

# auth_response_data = auth_response.json()

# access_token = auth_response_data['access_token']

# headers = {'Authorization': 'Bearer {token}'.format(token=access_token)}