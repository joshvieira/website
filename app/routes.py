from urllib.parse import urljoin

from bokeh.embed import server_document
from flask import render_template, request

from app import app


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/optimal-betting-when-odds-are-random")
def kelly_betting():
    return render_template("optimal-betting-when-odds-are-random.html")


@app.route("/vix-curve")
def vix_curve():
    # Bokeh's autoload script needs an absolute URL to open its websocket
    url = urljoin(request.host_url, app.config["VIX_CURVE_URL"])
    return render_template("vix-curve.html", script=server_document(url))
