from json import dumps
from flask import Flask, render_template, redirect, session, request, url_for
from app.forms.register_form import RegistrationForm
from app.forms.login_form import LoginForm
from app.forms.profile_form import ProfileForm
from app import database
from app.models.users import User

from flask_login import LoginManager, login_user, logout_user, current_user, login_required
import os
from app.models.user_game import UserGame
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
    user = db_sess.get(User, user_id)
    db_sess.close()
    return user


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
@login_required
def collection():
    sort_by = request.args.get('sort', 'time')
    status_filter = request.args.get('status_filter', 'all')
    data = get_owned_games(current_user.steam_id)
    games = data['response'].get('games', [])
    db_sess = database.create_session()
    try:
        user_statuses = {
            ug.game_id: ug.status
            for ug in db_sess.query(UserGame).filter(UserGame.user_id == current_user.id).all()
        }
        processed_games = []
        for game in games:
            appid_str = str(game.get('appid'))
            current_status = user_statuses.get(appid_str, 'owned')
            game['current_status'] = user_statuses.get(appid_str, 'owned')
            if status_filter == 'all' or current_status == status_filter:
                processed_games.append(game)
        if sort_by == 'alphabet':
            processed_games = sorted(processed_games, key=lambda game: game.get('name', '').lower())
        elif sort_by == 'status':

            priority = {
                'playing': 1,
                'toplay': 2,
                'beaten': 3,
                'owned': 4,
                'dropped': 5
            }
            processed_games = sorted(processed_games,
                                     key=lambda g: priority.get(g.get('current_status'), 99))
        else:
            processed_games = sorted(processed_games,
                                     key=lambda game: game.get('playtime_forever', 0), reverse=True)
        return render_template('collection.html', games=processed_games,
                               game_count=len(processed_games),
                               sort_by=sort_by, current_filter=status_filter)
    finally:
        db_sess.close()


@app.route('/update_status', methods=['POST'])
@login_required
def update_status():
    data = request.json
    game_id = str(data.get('game_id'))
    new_status = data.get('status')

    db_sess = database.create_session()
    user_game = db_sess.query(UserGame).filter(
        UserGame.user_id == current_user.id,
        UserGame.game_id == game_id
    ).first()

    if user_game:
        user_game.status = new_status
    else:
        user_game = UserGame(
            user_id=current_user.id,
            game_id=game_id,
            status=new_status
        )
        db_sess.add(user_game)

    db_sess.commit()
    return dumps({'success': True})


@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    form = ProfileForm()
    db_sess = database.create_session()
    user = db_sess.get(User, current_user.id)

    if request.method == 'GET':
        form.name.data = user.name
        form.email.data = user.email
        form.steam_id.data = user.steam_id

    if form.validate_on_submit():
        if form.name.data:
            user.name = form.name.data.strip()

        if form.email.data:
            user.email = form.email.data.strip()

        if form.steam_id.data:
            user.steam_id = form.steam_id.data.strip()

        if form.new_password.data:
            if (not form.current_password.data and
                    not user.check_password(form.current_password.data)):
                return render_template('profile.html', title='Профиль', form=form)
            user.set_password(form.new_password.data)

        if form.avatar.data:
            ext = os.path.splitext(form.avatar.data.filename)[1].lower()
            ava_filename = f'{user.name}_avatar{ext}'
            ava_path = os.path.join('app', 'static', 'img', 'avatars', ava_filename)
            # print(ava_path)
            form.avatar.data.save(ava_path)
            user.avatar = url_for('static', filename=f'img/avatars/{ava_filename}')

        db_sess.commit()
        return redirect('/')

    return render_template('profile.html', title='Профиль', form=form, avatar=user.avatar)


if __name__ == '__main__':
    database.global_init("app/tracker_db.db")
    app.run(port=8080)
