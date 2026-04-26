from flask import Flask, render_template, redirect
from app.forms.register_form import RegistrationForm
from app import database
from app.models.users import User

app = Flask(__name__, template_folder='app/templates')
app.config['SECRET_KEY'] = 'secret!'

@app.route('/')
@app.route('/index')
def index():
    return render_template('index.html')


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

        user = User(name=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db_session.add(user)
        db_session.commit()
        # return render_template('success.html')
        return redirect("/")
    return render_template('register.html', form=form)


@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        db_sess = db_session.create_session()
        user = db_sess.query(User).filter(User.email == form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember_me.data)
            return redirect('/')
        return render_template('login.html', message='Неверный логин или пароль', form=form)
    return render_template('login.html', title='Авторизация', form=form)


if __name__ == '__main__':
    database.global_init("app/tracker_db.db")
    app.run(port=8080)
