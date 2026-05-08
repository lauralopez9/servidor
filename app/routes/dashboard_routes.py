from flask import Blueprint, current_app, render_template
from flask_login import login_required

from app.models import Product
from app.services import get_dashboard_stats


dashboard_bp = Blueprint("dashboard", __name__, url_prefix="/dashboard")


@dashboard_bp.route("/")
@login_required
def index():
    low_stock_limit = current_app.config["LOW_STOCK_LIMIT"]
    stats = get_dashboard_stats(low_stock_limit)
    stock_alerts = (
        Product.query.filter_by(activo=True)
        .filter(Product.stock < low_stock_limit)
        .order_by(Product.stock.asc())
        .limit(6)
        .all()
    )
    return render_template("dashboard.html", stats=stats, stock_alerts=stock_alerts)
