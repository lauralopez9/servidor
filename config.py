import os
from pathlib import Path

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "cambiar-esta-clave-en-produccion")

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        (
            f"mysql+pymysql://{os.getenv('MYSQL_USER', 'inventario_user')}:"
            f"{os.getenv('MYSQL_PASSWORD', 'inventario_pass')}@"
            f"{os.getenv('MYSQL_HOST', 'localhost')}:"
            f"{os.getenv('MYSQL_PORT', '3306')}/"
            f"{os.getenv('MYSQL_DATABASE', 'inventario_tienda')}"
        ),
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    WTF_CSRF_ENABLED = True
    LOW_STOCK_LIMIT = int(os.getenv("LOW_STOCK_LIMIT", "5"))
    ITEMS_PER_PAGE = int(os.getenv("ITEMS_PER_PAGE", "8"))
