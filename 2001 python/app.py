import importlib.util
import pkgutil

# Flask 2.2.2 expects pkgutil.get_loader, removed by newer Python releases.
if not hasattr(pkgutil, "get_loader"):
    def get_loader(module_name):
        spec = importlib.util.find_spec(module_name)
        return spec.loader if spec is not None else None

    pkgutil.get_loader = get_loader

from flask import render_template

import config
from config import db
from models import Person

app = config.connex_app
app.add_api(config.basedir / "swagger.yml")

with config.app.app_context():
    db.create_all()

@app.route("/")
def home():
    people = Person.query.all()
    return render_template("home.html", people=people)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
