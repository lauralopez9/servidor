from app.extensions import db


class Category(db.Model):
    __tablename__ = "categorias"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), unique=True, nullable=False)

    productos = db.relationship("Product", back_populates="categoria", lazy=True)

    def __repr__(self):
        return f"<Category {self.nombre}>"
