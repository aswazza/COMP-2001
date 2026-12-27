import os

from flask_marshmallow import Marshmallow
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.engine import URL

db = SQLAlchemy()
ma = Marshmallow()

def init_extensions(app):
    password = os.environ.get("DB_PASSWORD")
    if not password:
        raise RuntimeError("DB_PASSWORD is required")

    app.config["SQLALCHEMY_DATABASE_URI"] = str(URL.create(
        "mssql+pyodbc",
        username=os.environ.get("DB_USERNAME", "ABinney"),
        password=os.environ.get("DB_PASSWORD", "DnwD770"),
        host=os.environ.get("DB_SERVER", "dist-6-505.uopnet.plymouth.ac.uk"),
        database=os.environ.get("DB_NAME", "COMP2001_ABinney"),
        query={
            "driver": "ODBC Driver 17 for SQL Server",
            "Encrypt": "yes",
            "TrustServerCertificate": "yes",
        },
    ))
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)
    ma.init_app(app)
