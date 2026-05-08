from sqlalchemy import func

from app.extensions import db
from app.models import Movement, Product, User


def get_dashboard_stats(low_stock_limit=5):
    active_products = Product.query.filter_by(activo=True)

    total_products = active_products.count()
    out_of_stock = active_products.filter(Product.stock <= 0).count()
    low_stock = active_products.filter(
        Product.stock > 0,
        Product.stock < low_stock_limit,
    ).count()
    total_inventory = (
        db.session.query(func.coalesce(func.sum(Product.stock), 0))
        .filter(Product.activo.is_(True))
        .scalar()
    )
    recent_movements = (
        Movement.query.join(Product)
        .filter(Product.activo.is_(True))
        .order_by(Movement.fecha.desc())
        .limit(6)
        .all()
    )
    total_users = User.query.count()

    return {
        "total_products": total_products,
        "out_of_stock": out_of_stock,
        "low_stock": low_stock,
        "total_inventory": int(total_inventory or 0),
        "recent_movements": recent_movements,
        "total_users": total_users,
    }
