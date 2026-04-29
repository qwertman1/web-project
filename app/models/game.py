from app import database
from werkzeug.security import generate_password_hash
import sqlalchemy
from app.database import SqlAlchemyBase
from sqlalchemy import orm

class Game(SqlAlchemyBase):
    __tablename__ = 'game'
    id = sqlalchemy.Column(sqlalchemy.Integer, primary_key=True)
    title = sqlalchemy.Column(sqlalchemy.String, unique=True)
    slug = sqlalchemy.Column(sqlalchemy.String)
    description = sqlalchemy.Column(sqlalchemy.String)
    genres = sqlalchemy.Column(sqlalchemy.String)
    developer = sqlalchemy.Column(sqlalchemy.String)
    platform = sqlalchemy.Column(sqlalchemy.String)
    tags = sqlalchemy.Column(sqlalchemy.String)
    release_date = sqlalchemy.Column(sqlalchemy.String)
    game_url = sqlalchemy.Column(sqlalchemy.String)
    image = sqlalchemy.Column(sqlalchemy.String)

