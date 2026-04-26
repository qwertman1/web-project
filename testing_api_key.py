import pprint
import requests

server_address = 'https://api.rawg.io/api/games/portal-2?key='
api_key = 'dca385b74c3745788d3bf101ebacc78f'
geocoder_request = f'{server_address}{api_key}&format=json'

response = requests.get(geocoder_request)
if response:
    json_response = response.json()
    pprint.pprint(json_response)
else:
    print("Ошибка выполнения запроса:")
    print(geocoder_request)
    print("Http статус:", response.status_code, "(", response.reason, ")")
