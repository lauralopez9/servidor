from sqlalchemy import func

from app.models import Movement, Product


def get_report_data():
    low_stock_products = (
        Product.query.filter_by(activo=True)
        .order_by(Product.stock.asc(), Product.nombre.asc())
        .limit(10)
        .all()
    )

    most_moved_products = (
        Product.query.join(Movement)
        .filter(Product.activo.is_(True))
        .with_entities(Product.nombre, func.coalesce(func.sum(Movement.cantidad), 0).label("total"))
        .group_by(Product.id, Product.nombre)
        .order_by(func.sum(Movement.cantidad).desc())
        .limit(10)
        .all()
    )

    movement_history = (
        Movement.query.join(Product)
        .filter(Product.activo.is_(True))
        .order_by(Movement.fecha.desc())
        .limit(25)
        .all()
    )

    return {
        "low_stock_products": low_stock_products,
        "most_moved_products": most_moved_products,
        "movement_history": movement_history,
    }
