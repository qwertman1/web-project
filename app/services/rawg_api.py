import requests
import pprint
from app import database
from app.models.users import User


RAWG_API = 'dca385b74c3745788d3bf101ebacc78f'

def get_game_info(game_title):
    server_address = f'https://api.rawg.io/api/games/{game_title}?key={RAWG_API}'
    response = requests.get(server_address)
    if not response:
        print("Ошибка выполнения запроса:")
        print(server_address)
    return response.json()

pprint.pprint((get_game_info('Dota-2')))