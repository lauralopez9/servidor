from flask_wtf import FlaskForm
from wtforms import PasswordField, SelectField, StringField, SubmitField
from wtforms.validators import DataRequired, Length, Optional


class LoginForm(FlaskForm):
    username = StringField(
        "Usuario",
        validators=[DataRequired(message="Ingresa tu usuario."), Length(max=80)],
    )
    password = PasswordField(
        "Contrasena",
        validators=[DataRequired(message="Ingresa tu contrasena.")],
    )
    submit = SubmitField("Iniciar sesion")


class UserForm(FlaskForm):
    username = StringField(
        "Usuario",
        validators=[DataRequired(message="El usuario es obligatorio."), Length(max=80)],
    )
    password = PasswordField(
        "Contrasena",
        validators=[
            Optional(),
            Length(min=6, message="La contrasena debe tener al menos 6 caracteres."),
        ],
    )
    rol = SelectField(
        "Rol",
        choices=[("admin", "Administrador"), ("empleado", "Empleado")],
        validators=[DataRequired()],
    )
    submit = SubmitField("Guardar usuario")
