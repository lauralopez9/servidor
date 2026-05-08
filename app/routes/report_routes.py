from flask import Blueprint, render_template
from flask_login import login_required

from app.services import get_report_data
from app.utils.decorators import admin_required


report_bp = Blueprint("reports", __name__, url_prefix="/reportes")


@report_bp.route("/")
@login_required
@admin_required
def index():
    data = get_report_data()
    return render_template("reportes/index.html", **data)
