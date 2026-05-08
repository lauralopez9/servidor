from flask_wtf import FlaskForm
from wtforms import DecimalField, IntegerField, StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Length, NumberRange, Optional


class ProductForm(FlaskForm):
    nombre = StringField(
        "Nombre",
        validators=[DataRequired(message="El nombre es obligatorio."), Length(max=150)],
    )
    categoria = StringField(
        "Categoria",
        validators=[
            DataRequired(message="La categoria es obligatoria."),
            Length(max=120),
        ],
    )
    precio = DecimalField(
        "Precio",
        places=2,
        validators=[
            DataRequired(message="El precio es obligatorio."),
            NumberRange(min=0, message="El precio no puede ser negativo."),
        ],
    )
    stock = IntegerField(
        "Stock",
        validators=[
            DataRequired(message="El stock es obligatorio."),
            NumberRange(min=0, message="El stock no puede ser negativo."),
        ],
    )
    proveedor = StringField("Proveedor", validators=[Optional(), Length(max=150)])
    descripcion = TextAreaField("Descripcion", validators=[Optional(), Length(max=500)])
    submit = SubmitField("Guardar producto")
