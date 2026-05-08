from sqlalchemy import text

from app import create_app
from app.extensions import db


app = create_app()

with app.app_context():
    role_exists = db.session.execute(
        text(
            """
            SELECT COUNT(1)
            FROM information_schema.COLUMNS
            WHERE TABLE_SCHEMA = DATABASE()
              AND TABLE_NAME = 'usuarios'
              AND COLUMN_NAME = 'rol'
            """
        )
    ).scalar()

    if not role_exists:
        db.session.execute(
            text(
                """
                ALTER TABLE usuarios
                ADD COLUMN rol ENUM('admin', 'empleado')
                NOT NULL DEFAULT 'empleado'
                AFTER password_hash
                """
            )
        )

    db.session.execute(
        text("UPDATE usuarios SET rol = 'admin' WHERE username = 'admin'")
    )
    db.session.commit()

    users = db.session.execute(
        text("SELECT id, username, rol FROM usuarios ORDER BY id")
    ).fetchall()
    print("Migracion RBAC aplicada.")
    for user in users:
        print(user)
