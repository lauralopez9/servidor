from flask import Blueprint, flash, redirect, render_template, url_for
from flask_login import current_user, login_required
from werkzeug.security import generate_password_hash

from app.extensions import db
from app.forms import UserForm
from app.models import User
from app.utils.decorators import admin_required


user_bp = Blueprint("users", __name__, url_prefix="/usuarios")


@user_bp.route("/")
@login_required
@admin_required
def index():
    users = User.query.order_by(User.created_at.desc()).all()
    return render_template("usuarios/index.html", users=users)


@user_bp.route("/nuevo", methods=["GET", "POST"])
@login_required
@admin_required
def create():
    form = UserForm()

    if form.validate_on_submit():
        username = form.username.data.strip()
        if not form.password.data:
            flash("La contrasena es obligatoria para crear usuarios.", "danger")
            return render_template("usuarios/form.html", form=form, title="Nuevo usuario")

        if User.query.filter_by(username=username).first():
            flash("Ya existe un usuario con ese nombre.", "danger")
            return render_template("usuarios/form.html", form=form, title="Nuevo usuario")

        user = User(
            username=username,
            password_hash=generate_password_hash(form.password.data),
            rol=form.rol.data,
        )
        db.session.add(user)
        db.session.commit()
        flash("Usuario creado correctamente.", "success")
        return redirect(url_for("users.index"))

    return render_template("usuarios/form.html", form=form, title="Nuevo usuario")


@user_bp.route("/<int:user_id>/editar", methods=["GET", "POST"])
@login_required
@admin_required
def edit(user_id):
    user = db.get_or_404(User, user_id)
    form = UserForm(obj=user)

    if form.validate_on_submit():
        username = form.username.data.strip()
        existing_user = User.query.filter(
            User.username == username,
            User.id != user.id,
        ).first()
        if existing_user:
            flash("Ya existe otro usuario con ese nombre.", "danger")
            return render_template("usuarios/form.html", form=form, title="Editar usuario")

        user.username = username
        user.rol = form.rol.data
        if form.password.data:
            user.password_hash = generate_password_hash(form.password.data)

        db.session.commit()
        flash("Usuario actualizado correctamente.", "success")
        return redirect(url_for("users.index"))

    form.password.data = ""
    return render_template("usuarios/form.html", form=form, title="Editar usuario")


@user_bp.route("/<int:user_id>/eliminar", methods=["POST"])
@login_required
@admin_required
def delete(user_id):
    user = db.get_or_404(User, user_id)
    if user.id == current_user.id:
        flash("No puedes eliminar tu propio usuario activo.", "warning")
        return redirect(url_for("users.index"))

    db.session.delete(user)
    db.session.commit()
    flash("Usuario eliminado correctamente.", "info")
    return redirect(url_for("users.index"))
