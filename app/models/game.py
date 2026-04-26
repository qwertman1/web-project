from app import database
from werkzeug.security import generate_password_hash
import sqlalchemy
from app.database import SqlAlchemyBase
from sqlalchemy import orm

class Game(SqlAlchemyBase):
    __tablename__ = 'game'
    id = sqlalchemy.Column(sqlalchemy.Integer, primary_key=True)
    title = sqlalchemy.Column(sqlalchemy.String)
    description = sqlalchemy.Column(sqlalchemy.String)
    genres = sqlalchemy.Column(sqlalchemy.String)