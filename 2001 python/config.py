import os
import pathlib
from urllib.parse import quote_plus

import connexion
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow

basedir = pathlib.Path(__file__).parent.resolve()
connex_app = connexion.App(__name__, specification_dir=basedir)
app = connex_app.app

database_url = os.getenv("DATABASE_URL")

if database_url:
    USE_SQLITE = database_url.startswith("sqlite:")
    app.config["SQLALCHEMY_DATABASE_URI"] = database_url
else:
    server = os.getenv("SQL_SERVER", "")
    database = os.getenv("SQL_DATABASE", "")
    username = os.getenv("SQL_USERNAME", "")
    password = os.getenv("SQL_PASSWORD", "")

    if server and database and username and password:
        driver = os.getenv("SQL_ODBC_DRIVER", "ODBC Driver 18 for SQL Server")
        odbc_connection = (
            f"DRIVER={{{driver}}};"
            f"SERVER={server};"
            f"DATABASE={database};"
            f"UID={username};"
            f"PWD={password};"
            "TrustServerCertificate=yes;"
            "Encrypt=yes;"
        )
        app.config["SQLALCHEMY_DATABASE_URI"] = (
            "mssql+pyodbc:///?odbc_connect="
            f"{quote_plus(odbc_connection)}"
        )
        USE_SQLITE = False
    else:
        sqlite_path = os.getenv("SQLITE_DB_PATH", str(basedir / "people.db"))
        app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{sqlite_path}"
        USE_SQLITE = True

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)
ma = Marshmallow(app)
