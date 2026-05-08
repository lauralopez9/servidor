from flask import Blueprint, current_app, flash, redirect, render_template, request, url_for
from flask_login import login_required
from sqlalchemy import or_

from app.extensions import db
from app.forms import ProductForm
from app.models import Product
from app.services import create_product, delete_product, update_product
from app.utils.decorators import admin_required


product_bp = Blueprint("products", __name__, url_prefix="/productos")


@product_bp.route("/")
@login_required
def index():
    page = request.args.get("page", 1, type=int)
    query_text = request.args.get("q", "", type=str).strip()
    query = Product.query.filter_by(activo=True)

    if query_text:
        search = f"%{query_text}%"
        query = query.filter(
            or_(
                Product.nombre.ilike(search),
                Product.proveedor.ilike(search),
            )
        )

    products = query.order_by(Product.nombre.asc()).paginate(
        page=page,
        per_page=current_app.config["ITEMS_PER_PAGE"],
        error_out=False,
    )
    return render_template("productos/index.html", products=products, query_text=query_text)


@product_bp.route("/nuevo", methods=["GET", "POST"])
@login_required
@admin_required
def create():
    form = ProductForm()
    if form.validate_on_submit():
        create_product(form)
        flash("Producto creado correctamente.", "success")
        return redirect(url_for("products.index"))

    return render_template("productos/form.html", form=form, title="Nuevo producto")


@product_bp.route("/<int:product_id>/editar", methods=["GET", "POST"])
@login_required
@admin_required
def edit(product_id):
    product = db.get_or_404(Product, product_id)
    if not product.activo:
        flash("El producto solicitado no esta disponible.", "warning")
        return redirect(url_for("products.index"))

    form = ProductForm(obj=product)
    if request.method == "GET":
        form.categoria.data = product.categoria.nombre

    if form.validate_on_submit():
        update_product(product, form)
        flash("Producto actualizado correctamente.", "success")
        return redirect(url_for("products.index"))

    return render_template("productos/form.html", form=form, title="Editar producto")


@product_bp.route("/<int:product_id>/eliminar", methods=["POST"])
@login_required
@admin_required
def delete(product_id):
    product = db.get_or_404(Product, product_id)
    delete_product(product)
    flash("Producto eliminado del listado.", "info")
    return redirect(url_for("products.index"))
