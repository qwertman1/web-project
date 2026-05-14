import requests
import os
from app import database
from app.models.users import User

STEAM_API = 'BB14B144A9534637E12A1DB7836B1C43'


def get_owned_games(steam_id):
    server_address = (
        f'https://api.steampowered.com/IPlayerService/GetOwnedGames/v0001/?key={STEAM_API}&steamid={steam_id}&include_appinfo=true'
        f'&include_played_free_games=true&format=json')
    response = requests.get(server_address)
    if not response:
        return server_address
    return response.json()


def get_name_and_avatar(steam_id):
    server_address = f'https://api.steampowered.com/ISteamUser/GetPlayerSummaries/v0002/?key={STEAM_API}&steamids={steam_id}'
    response = requests.get(server_address)
    if not response:
        return None
    return response.json()


def save_avatar(steam_id):
    data = get_name_and_avatar(steam_id)
    player = data["response"]["players"][0]
    ava_url = player["avatarfull"]

    db_sess = database.create_session()
    user = db_sess.query(User).filter(User.steam_id == steam_id).first()
    user_name = user.name if user else "user"
    ava_filename = f"{user_name}_avatar.png"

    directory = 'app/static/img/avatars/'
    if not os.path.exists(directory):
        os.makedirs(directory)

    with open(os.path.join(directory, ava_filename), "wb") as f:
        f.write(requests.get(ava_url).content)

    return ava_filename