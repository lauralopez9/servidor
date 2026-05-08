from datetime import datetime

from flask_login import UserMixin
from werkzeug.security import check_password_hash

from app.extensions import db


class User(UserMixin, db.Model):
    __tablename__ = "usuarios"

    ROLE_ADMIN = "admin"
    ROLE_EMPLOYEE = "empleado"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    rol = db.Column(
        db.Enum(ROLE_ADMIN, ROLE_EMPLOYEE),
        nullable=False,
        default=ROLE_EMPLOYEE,
    )
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    @property
    def is_admin(self):
        return self.rol == self.ROLE_ADMIN

    @property
    def is_employee(self):
        return self.rol == self.ROLE_EMPLOYEE

    def __repr__(self):
        return f"<User {self.username} ({self.rol})>"
