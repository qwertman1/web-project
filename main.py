from flask import Flask, render_template, redirect
from app.models.users import create_new_user
from app.forms.register_form import RegistrationForm
from app import database
from app.models.users import User

app = Flask(__name__, template_folder='app/templates')
app.config['SECRET_KEY'] = 'secret!'

app = Flask(__name__, template_folder='app/templates')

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
        print(4)
        username = form.username.data
        email = form.email.data
        password = form.password.data
        print(5)
        create_new_user(username=username, email=email, password=password)
        print(6)
        # return render_template('success.html')
        return redirect("/")
    return render_template('register.html', form=form)


@app.route('/login', methods=['GET', 'POST'])
def login():
    pass


if __name__ == '__main__':
    app.run(port=8080)
