from datetime import datetime

from app.extensions import db


class Movement(db.Model):
    __tablename__ = "movimientos"

    id = db.Column(db.Integer, primary_key=True)
    producto_id = db.Column(db.Integer, db.ForeignKey("productos.id"), nullable=False)
    tipo_movimiento = db.Column(db.Enum("entrada", "salida"), nullable=False)
    cantidad = db.Column(db.Integer, nullable=False)
    observacion = db.Column(db.String(255))
    fecha = db.Column(db.DateTime, default=datetime.utcnow, nullable=False, index=True)

    producto = db.relationship("Product", back_populates="movimientos")

    @property
    def tipo_badge(self):
        return "success" if self.tipo_movimiento == "entrada" else "danger"

    def __repr__(self):
        return f"<Movement {self.tipo_movimiento} {self.cantidad}>"
