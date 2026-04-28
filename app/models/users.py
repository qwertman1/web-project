import datetime as dt
from werkzeug.security import generate_password_hash, check_password_hash
import sqlalchemy
from app.database import SqlAlchemyBase
from sqlalchemy import orm
from flask_login import UserMixin

SqlAlchemyBase = SqlAlchemyBase
__factory = None


class User(SqlAlchemyBase, UserMixin):
    __tablename__ = 'users'

    id = sqlalchemy.Column(sqlalchemy.Integer, primary_key=True, autoincrement=True)
    name = sqlalchemy.Column(sqlalchemy.String, nullable=True, unique=True)
    email = sqlalchemy.Column(sqlalchemy.String,
                              index=True, unique=True, nullable=True)
    hashed_password = sqlalchemy.Column(sqlalchemy.String, nullable=True)
    steam_id = sqlalchemy.Column(sqlalchemy.String, nullable=True, unique=True)
    created_date = sqlalchemy.Column(sqlalchemy.DateTime, default=dt.datetime.now)
    avatar = sqlalchemy.Column(sqlalchemy.String, nullable=True)

    #user = orm.relationship('User', back_populates='user')

    def set_password(self, password):
        self.hashed_password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.hashed_password, password)