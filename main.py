from PyQt6.lupdate.user import User
from flask import Flask, render_template

from app.forms.register_form import RegistrationForm

app = Flask(__name__, template_folder='app/templates')

@app.route('/')
@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        username = form.username.data
        email = form.email.data
        password = form.password.data
        user = User(username=username, email=email, password=password)

@app.route('/login', methods=['GET', 'POST'])
def login():
    pass

if __name__ == '__main__':
    app.run()
