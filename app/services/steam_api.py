# steam_api.py - сервис для работы с API Steam для получения информации о играх и пользователях на его аккаунте
# он самый главный для получения информации, что потом использовать в rawg api
import pprint
import requests

STEAM_API = 'BB14B144A9534637E12A1DB7836B1C43'

def get_owned_games():
    server_address = (f'https://api.steampowered.com/IPlayerService/GetOwnedGames/v0001/?key={STEAM_API}&steamid=76561199452314701&include_appinfo=true'
                      f'&include_played_free_games=true&format=json')

    response = requests.get(server_address)
    if not response:
        print("Ошибка выполнения запроса:")
        return server_address
    return response.json()


def get_name_and_avatar():
    server_address = f'https://api.steampowered.com/ISteamUser/GetPlayerSummaries/v0002/?key={STEAM_API}&steamids=76561199452314701'
    response = requests.get(server_address)
    if not response:
        print("Ошибка выполнения запроса:")
        return server_address
    return response.json()


pprint.pprint(get_name_and_avatar())