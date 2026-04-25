#from app.models.users import User
#from app.utils.database import db
from werkzeug.security import generate_password_hash

def create_new_user(username, email, password):
    hashed_pw = generate_password_hash(password)
    new_user = User(username=username, email=email, password_hash=hashed_pw)
    db.session.add(new_user)
    db.session.commit()
    return new_user