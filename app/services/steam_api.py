# steam_api.py - сервис для работы с API Steam для получения информации о играх и пользователях на его аккаунте
# он самый главный для получения информации, что потом использовать в rawg api
import requests
import pprint
from app import database
from app.models.users import User

STEAM_API = 'BB14B144A9534637E12A1DB7836B1C43'

def get_owned_games(steam_id):
    server_address = (f'https://api.steampowered.com/IPlayerService/GetOwnedGames/v0001/?key={STEAM_API}&steamid={steam_id}&include_appinfo=true'
                      f'&include_played_free_games=true&format=json')

    response = requests.get(server_address)
    if not response:
        print("Ошибка выполнения запроса:")
        return server_address
    return response.json()


def get_name_and_avatar(steam_id):
    server_address = f'https://api.steampowered.com/ISteamUser/GetPlayerSummaries/v0002/?key={STEAM_API}&steamids={steam_id}'
    response = requests.get(server_address)
    if not response:
        print("Ошибка выполнения запроса:")
        print(server_address)
        return None
    return response.json()


def save_avatar(steam_id):
    data = get_name_and_avatar(steam_id)
    player = data["response"]["players"][0]
    ava_url = player["avatarfull"]
    db_sess = database.create_session()
    user_name = db_sess.query(User.name).filter(User.steam_id == steam_id).first()[0]
    ava_filename = f"{user_name}_avatar.png"

    with open(f'app/static/img/avatars/{ava_filename}', "wb") as f:
        f.write(requests.get(ava_url).content)
    return ava_filename

pprint.pprint(get_owned_games(76561199041431019))