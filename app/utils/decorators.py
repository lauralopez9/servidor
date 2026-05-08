from functools import wraps

from flask import abort, flash, redirect, url_for
from flask_login import current_user


def roles_required(*roles):
    def decorator(view_func):
        @wraps(view_func)
        def wrapped_view(*args, **kwargs):
            if not current_user.is_authenticated:
                return redirect(url_for("auth.login"))

            if current_user.rol not in roles:
                flash("No tienes permisos para acceder a esta seccion.", "danger")
                return abort(403)

            return view_func(*args, **kwargs)

        return wrapped_view

    return decorator


def admin_required(view_func):
    return roles_required("admin")(view_func)
