from flask import Blueprint, current_app, flash, redirect, render_template, request, url_for
from flask_login import login_required

from app.extensions import db
from app.forms import MovementForm
from app.models import Movement, Product
from app.services import InventoryError, register_movement


movement_bp = Blueprint("movements", __name__, url_prefix="/movimientos")


def load_product_choices(form):
    products = Product.query.filter_by(activo=True).order_by(Product.nombre.asc()).all()
    form.producto_id.choices = [(product.id, product.nombre) for product in products]
    return products


@movement_bp.route("/")
@login_required
def index():
    page = request.args.get("page", 1, type=int)
    movements = (
        Movement.query.join(Product)
        .filter(Product.activo.is_(True))
        .order_by(Movement.fecha.desc())
        .paginate(
            page=page,
            per_page=current_app.config["ITEMS_PER_PAGE"],
            error_out=False,
        )
    )
    return render_template("movimientos/index.html", movements=movements)


@movement_bp.route("/nuevo", methods=["GET", "POST"])
@login_required
def create():
    form = MovementForm()
    products = load_product_choices(form)

    if not products:
        flash("Primero debes crear un producto para registrar movimientos.", "warning")
        return redirect(url_for("products.create"))

    if form.validate_on_submit():
        product = db.get_or_404(Product, form.producto_id.data)
        try:
            register_movement(
                product=product,
                tipo_movimiento=form.tipo_movimiento.data,
                cantidad=form.cantidad.data,
                observacion=form.observacion.data,
            )
            flash("Movimiento registrado y stock actualizado.", "success")
            return redirect(url_for("movements.index"))
        except InventoryError as error:
            flash(str(error), "danger")

    return render_template("movimientos/form.html", form=form)
