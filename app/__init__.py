from flask import Flask, render_template

from config import Config

from .extensions import csrf, db, login_manager


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    csrf.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Debes iniciar sesion para continuar."
    login_manager.login_message_category = "warning"

    from .models import User

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    register_blueprints(app)
    register_error_handlers(app)
    register_cli_commands(app)

    return app


def register_blueprints(app):
    from .routes.auth_routes import auth_bp
    from .routes.dashboard_routes import dashboard_bp
    from .routes.movement_routes import movement_bp
    from .routes.product_routes import product_bp
    from .routes.report_routes import report_bp
    from .routes.user_routes import user_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(product_bp)
    app.register_blueprint(movement_bp)
    app.register_blueprint(report_bp)
    app.register_blueprint(user_bp)


def register_error_handlers(app):
    @app.errorhandler(404)
    def not_found(error):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def server_error(error):
        db.session.rollback()
        return render_template("errors/500.html"), 500

    @app.errorhandler(403)
    def forbidden(error):
        return render_template("errors/403.html"), 403


def register_cli_commands(app):
    @app.cli.command("init-db")
    def init_db():
        """Create tables and a default administrator for demos."""
        from werkzeug.security import generate_password_hash

        from .models import Category, User

        db.create_all()

        default_categories = ["Abarrotes", "Bebidas", "Aseo", "Lacteos", "Snacks"]
        for name in default_categories:
            if not Category.query.filter_by(nombre=name).first():
                db.session.add(Category(nombre=name))

        if not User.query.filter_by(username="admin").first():
            db.session.add(
                User(
                    username="admin",
                    password_hash=generate_password_hash("admin123"),
                    rol=User.ROLE_ADMIN,
                )
            )
        else:
            admin = User.query.filter_by(username="admin").first()
            admin.rol = User.ROLE_ADMIN

        db.session.commit()
        print("Base de datos inicializada. Usuario: admin / admin123")
