import os

from flask import Flask
from dotenv import load_dotenv
from werkzeug.middleware.proxy_fix import ProxyFix

load_dotenv()
app = Flask(__name__)
# nginx terminates TLS and is the only client of Gunicorn (bound to 127.0.0.1),
# so trust its X-Forwarded-Proto: url_for and request.host_url then use https
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1)

# Where the VIX curve app is served. It runs from the rainmaker repo; nginx
# proxies /apps/ to it (deploy/nginx). A path is resolved against the request's
# host; development sets a full URL (see docker-compose-dev.yml).
app.config["VIX_CURVE_URL"] = os.getenv("VIX_CURVE_URL", "/apps/vix_curve")

from app import routes  # noqa: E402,F401


if os.getenv("ENV") == "prod":
    app.config.update(SECRET_KEY=os.getenv("FLASK_SECRET_KEY"))
