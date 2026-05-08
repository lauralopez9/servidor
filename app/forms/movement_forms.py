from flask_wtf import FlaskForm
from wtforms import IntegerField, SelectField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Length, NumberRange, Optional


class MovementForm(FlaskForm):
    producto_id = SelectField(
        "Producto",
        coerce=int,
        validators=[DataRequired(message="Selecciona un producto.")],
    )
    tipo_movimiento = SelectField(
        "Tipo de movimiento",
        choices=[("entrada", "Entrada"), ("salida", "Salida")],
        validators=[DataRequired()],
    )
    cantidad = IntegerField(
        "Cantidad",
        validators=[
            DataRequired(message="La cantidad es obligatoria."),
            NumberRange(min=1, message="La cantidad debe ser mayor a cero."),
        ],
    )
    observacion = TextAreaField("Observacion", validators=[Optional(), Length(max=255)])
    submit = SubmitField("Registrar movimiento")
