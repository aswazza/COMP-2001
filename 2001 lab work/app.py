# app.py

import os

import connexion
from flask import redirect, render_template

from config import init_extensions


app = connexion.App(__name__, specification_dir="./")
init_extensions(app.app)
app.add_api("swagger.yml")


@app.app.after_request
def security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Cache-Control"] = "no-store"
    return response


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/swagger")
@app.route("/swagger/")
def swagger_docs():
    return redirect("/api/ui/", code=302)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "8000")),
        debug=os.environ.get("FLASK_DEBUG", "false").lower() == "true",
    )
