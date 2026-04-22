from flask import Blueprint, render_template, redirect, url_for, flash
from app.forms.register_form import RegistrationForm
from app.services.user_service import create_new_user

user_bp = Blueprint('user', __name__)


@user_bp.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        create_new_user(form.username.data, form.email.data, form.password.data)
        flash('Аккаунт создан! Теперь вы можете войти.', 'success')
        return redirect(url_for('user.login'))
    return render_template('register.html', title='Регистрация', form=form)
