import pprint

import requests

server_address = 'https://api.rawg.io/api/games/portal-2?key='
api_key = 'dca385b74c3745788d3bf101ebacc78f'
steam_api = 'BB14B144A9534637E12A1DB7836B1C43'
# http://api.steampowered.com/ISteamUser/ResolveVanityURL/v0001/?key=XXXXXXXXXXXXXXXXXXXXXXX&vanityurl=userVanityUrlName <--- для нахождения  id
steam_address = f'https://api.steampowered.com/ISteamUser/ResolveVanityURL/v0001/?key={steam_api}&vanityurl=artichokez'
steam_address2 = f'https://api.steampowered.com/IPlayerService/GetRecentlyPlayedGames/v0001/?key={steam_api}&steamid=76561199041431019&format=json'
# 'https://api.steampowered.com/ISteamUser/ResolveVanityURL/v0001/?key=ВАШ_API_KEY&vanityurl=ЛИЧНАЯ_ССЫЛКА'
geocoder_request = f'{server_address}{api_key}&format=json'

response = requests.get(steam_address)
response2 = requests.get(steam_address2)
if response:
    json_response = response.json()
    json_response2 = response2.json()
    pprint.pprint(json_response)
    pprint.pprint(json_response2)
else:
    print("Ошибка выполнения запроса:")
    print(geocoder_request)
    print("Http статус:", response.status_code, "(", response.reason, ")")
