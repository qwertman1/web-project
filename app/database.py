import sqlalchemy as sa
import sqlalchemy.orm as orm
from sqlalchemy.orm import Session

SqlAlchemyBase = orm.declarative_base()

__factory = None


def global_init(db_file):
    global __factory
    if __factory:
        return
    if not db_file or not db_file.strip():
        raise Exception('No db file')
    connection_string = f'sqlite:///{db_file.strip()}'
    print(f'Db loaded: {connection_string}')
    engine = sa.create_engine(connection_string, echo=False)
    __factory = orm.sessionmaker(bind=engine)
    from .models import users, game, user_game
    SqlAlchemyBase.metadata.create_all(engine)


def create_session() -> Session:
    global __factory
    return __factory()
