from app import app


def get(path, **headers):
    app.config["VIX_CURVE_URL"] = "/apps/vix_curve"
    return app.test_client().get(path, headers=headers)


def test_embeds_the_app_over_https_behind_nginx():
    r = get("/vix-curve", Host="www.joshvieira.com", **{"X-Forwarded-Proto": "https"})
    assert r.status_code == 200
    assert "https://www.joshvieira.com/apps/vix_curve/autoload.js" in r.get_data(as_text=True)


def test_full_url_setting_is_used_as_is():
    app.config["VIX_CURVE_URL"] = "http://localhost:5007/apps/vix_curve"
    r = app.test_client().get("/vix-curve", headers={"Host": "localhost:5000"})
    assert "http://localhost:5007/apps/vix_curve/autoload.js" in r.get_data(as_text=True)
