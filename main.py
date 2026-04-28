from flask import Flask, render_template, redirect, session, g
from app.forms.register_form import RegistrationForm
from app.forms.login_form import LoginForm
from app import database
from app.models.users import User
from flask_login import LoginManager, login_user, logout_user, current_user, login_required

app = Flask(__name__, template_folder='app/templates', static_folder='app/static')
app.config['SECRET_KEY'] = 'secret!'
login_manager = LoginManager()
login_manager.init_app(app)


@login_manager.user_loader
def load_user(user_id):
    db_sess = database.create_session()
    return db_sess.get(User, user_id)


@app.route('/')
@app.route('/index')
def index():
    return render_template('index.html')


@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect('/')


@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        if form.password.data != form.confirm_password.data:
            return render_template('registation.html', title='Регистрация', form=form,
                                   message='Пароли не совпадают')
        print(1)
        db_session = database.create_session()
        print(2)
        if db_session.query(User).filter(User.email == form.email.data).first():
            print(3)
            return render_template('registation.html', title='Регистрация', form=form,
                                   message='Уже существует')

        user = User(name=form.username.data, email=form.email.data, steam_id=form.steam_id.data)
        user.set_password(form.password.data)
        db_session.add(user)
        db_session.commit()
        login_user(user, remember=True)
        return redirect("/")
    return render_template('register.html', form=form)


@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        db_sess = database.create_session()
        user = db_sess.query(User).filter(User.email == form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember_me.data)
            return redirect('/')
        return render_template('login.html', message='Неверный логин или пароль', form=form)
    return render_template('login.html', title='Авторизация', form=form)


@app.route('/wishlist')
def wishlist():
    return render_template('base.html', title='Wishlist')


if __name__ == '__main__':
    database.global_init("app/tracker_db.db")
    app.run(port=8080)
