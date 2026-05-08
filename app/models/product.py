from datetime import datetime

from app.extensions import db


class Product(db.Model):
    __tablename__ = "productos"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(150), nullable=False, index=True)
    descripcion = db.Column(db.Text)
    precio = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    stock = db.Column(db.Integer, nullable=False, default=0)
    categoria_id = db.Column(db.Integer, db.ForeignKey("categorias.id"), nullable=False)
    proveedor = db.Column(db.String(150))
    activo = db.Column(db.Boolean, default=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False,
    )

    categoria = db.relationship("Category", back_populates="productos")
    movimientos = db.relationship(
        "Movement",
        back_populates="producto",
        cascade="all, delete-orphan",
        lazy=True,
    )

    @property
    def estado(self):
        if self.stock <= 0:
            return "Agotado"
        if self.stock < 5:
            return "Stock bajo"
        return "Disponible"

    @property
    def estado_badge(self):
        if self.stock <= 0:
            return "danger"
        if self.stock < 5:
            return "warning"
        return "success"

    def __repr__(self):
        return f"<Product {self.nombre}>"
