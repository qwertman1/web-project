from app import database
from werkzeug.security import generate_password_hash
import sqlalchemy
from app.database import SqlAlchemyBase
from sqlalchemy import orm

SqlAlchemyBase = SqlAlchemyBase
__factory = None


class User(SqlAlchemyBase):
    __tablename__ = 'users'

    id = sqlalchemy.Column(sqlalchemy.Integer,
                           primary_key=True, autoincrement=True)
    name = sqlalchemy.Column(sqlalchemy.String)
    hashed_password = sqlalchemy.Column(sqlalchemy.String)
    email = sqlalchemy.Column(sqlalchemy.String, unique=True)

    user = orm.relationship('users', back_populates='user')


def create_new_user(username, email, password):
    db_sess = database.create_session()
    hashed_pw = generate_password_hash(password)
    new_user = User(username=username, email=email, hash_password=hashed_pw)
    db_sess.add(new_user)
    db_sess.commit()
    return new_user