from flask import Flask, render_template, redirect, session, request, url_for
from app.forms.register_form import RegistrationForm
from app.forms.login_form import LoginForm
from app.forms.profile_form import ProfileForm
from app import database
from app.models.users import User
from slugify import slugify
from flask_login import LoginManager, login_user, logout_user, current_user, login_required
import os
from app.models.game import Game
from app.services.steam_api import save_avatar, get_owned_games
from app.services.rawg_api import get_game_info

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
        db_session = database.create_session()
        if db_session.query(User).filter(User.email == form.email.data).first():
            return render_template('registation.html', title='Регистрация', form=form,
                                   message='Уже существует')
        user = User(name=form.username.data, email=form.email.data, steam_id=form.steam_id.data)
        user.set_password(form.password.data)
        db_session.add(user)
        db_session.commit()
        ava_filename = save_avatar(form.steam_id.data)
        user.avatar = url_for('static', filename=f'img/avatars/{ava_filename}')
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


@app.route('/collection')
def collection():
    file = get_owned_games(current_user.steam_id)
    game_count = file['response']['game_count']
    games = file['response']['games']
    db_sess = database.create_session()
    print(games[0]['name'])
    for i in range(game_count):
        slg_text = slugify(games[i]['name'])
        game = db_sess.query(Game).filter(Game.slug == slg_text).first()
        if not game:
            info = get_game_info(slg_text)
            if info:
                game = Game(release_date=info['released'], description=info['description'], image=info['background_image'], \
                            title=info['name_original'], slug=slg_text, developer=info['developers'][0]['name'])
                db_sess.add(game)
                db_sess.commit()
        return render_template('collection.html', title='Библиотека')


@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    form = ProfileForm()
    db_sess = database.create_session()
    user = db_sess.get(User, current_user.id)

    if request.method == 'GET':
        form.name.data = user.name
        form.email.data = user.email

    if form.validate_on_submit():
        if form.name.data:
            user.name = form.name.data.strip()

        if form.email.data:
            user.email = form.email.data.strip()

        if form.new_password.data:
            if (not form.current_password.data and
                    not user.check_password(form.current_password.data)):
                return render_template('profile.html', title='Профиль', form=form)
            user.set_password(form.new_password.data)

        if form.avatar.data:
            ext = os.path.splitext(form.avatar.data.filename)[1].lower()
            ava_filename = f'{user.name}_avatar{ext}'
            ava_path = os.path.join('app', 'static', 'img', 'avatars', ava_filename)
            print(ava_path)
            form.avatar.data.save(ava_path)
            user.avatar = url_for('static', filename=f'img/avatars/{ava_filename}')

        db_sess.commit()
        return redirect('/')

    return render_template('profile.html', title='Профиль', form=form, avatar=user.avatar)


if __name__ == '__main__':
    database.global_init("app/tracker_db.db")
    app.run(port=8080)
