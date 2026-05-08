from app.extensions import db
from app.models import Category, Movement, Product


class InventoryError(Exception):
    """Raised when a business rule prevents an inventory operation."""


def get_or_create_category(nombre):
    clean_name = nombre.strip().title()
    category = Category.query.filter(Category.nombre.ilike(clean_name)).first()
    if category:
        return category

    category = Category(nombre=clean_name)
    db.session.add(category)
    db.session.flush()
    return category


def create_product(form):
    category = get_or_create_category(form.categoria.data)
    product = Product(
        nombre=form.nombre.data.strip(),
        descripcion=form.descripcion.data,
        precio=form.precio.data,
        stock=form.stock.data,
        categoria=category,
        proveedor=form.proveedor.data.strip() if form.proveedor.data else None,
    )
    db.session.add(product)
    db.session.commit()
    return product


def update_product(product, form):
    product.categoria = get_or_create_category(form.categoria.data)
    product.nombre = form.nombre.data.strip()
    product.descripcion = form.descripcion.data
    product.precio = form.precio.data
    product.stock = form.stock.data
    product.proveedor = form.proveedor.data.strip() if form.proveedor.data else None
    db.session.commit()
    return product


def delete_product(product):
    product.activo = False
    db.session.commit()


def register_movement(product, tipo_movimiento, cantidad, observacion=None):
    if tipo_movimiento not in {"entrada", "salida"}:
        raise InventoryError("Tipo de movimiento no valido.")

    if cantidad <= 0:
        raise InventoryError("La cantidad debe ser mayor a cero.")

    if tipo_movimiento == "salida" and product.stock - cantidad < 0:
        raise InventoryError(
            f"No hay stock suficiente. Stock actual: {product.stock} unidades."
        )

    if tipo_movimiento == "entrada":
        product.stock += cantidad
    else:
        product.stock -= cantidad

    movement = Movement(
        producto=product,
        tipo_movimiento=tipo_movimiento,
        cantidad=cantidad,
        observacion=observacion,
    )
    db.session.add(movement)
    db.session.commit()
    return movement
