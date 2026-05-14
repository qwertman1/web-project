from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, FileField
from wtforms import EmailField, PasswordField, StringField, SubmitField
from wtforms.validators import Email, EqualTo, Length, Optional


class ProfileForm(FlaskForm):
    name = StringField(
        "Отображаемый никнейм",
        validators=[Optional(), Length(min=2, max=20)],
    )
    email = EmailField(
        "Email",
        validators=[Optional(), Email()],
    )
    steam_id = StringField(
        "Steam ID",
        validators=[Optional(), Length(min=17, max=17)],
    )
    avatar = FileField(
        "Аватар",
        validators=[Optional(),
                    FileAllowed(["jpg", "jpeg", "png", "webp"], "Этот формат не поддерживается")],
    )
    current_password = PasswordField(
        "Текущий пароль",
        validators=[Optional(), Length(min=8)],
    )
    new_password = PasswordField(
        "Новый пароль",
        validators=[Optional(), Length(min=8)],
    )
    confirm_new_password = PasswordField(
        "Подтвердите новый пароль",
        validators=[Optional(), EqualTo("new_password", message="Пароли не совпадают")],
    )
    submit = SubmitField("Сохранить изменения")
