import sqlalchemy
from app.database import SqlAlchemyBase


class UserGame(SqlAlchemyBase):
    __tablename__ = 'user_game'

    id = sqlalchemy.Column(sqlalchemy.Integer, primary_key=True, autoincrement=True)
    user_id = sqlalchemy.Column(sqlalchemy.Integer, sqlalchemy.ForeignKey("users.id"))
    game_id = sqlalchemy.Column(sqlalchemy.String, nullable=False)
    status = sqlalchemy.Column(sqlalchemy.String, default='owned')
