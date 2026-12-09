## Hello
This is the repo for the code that runs [my website](https://www.joshvieira.com/) of personal projects.

Two Docker containers run behind Nginx:
1. **web**: Flask app served by Gunicorn (`app/`)
2. **bokeh**: Bokeh server for the interactive electability chart (`projects/electability-in-2020/`)

The [VIX futures curve](https://joshvieira.com/vix-curve) page embeds a Bokeh app that runs
from the [rainmaker](https://github.com/joshvieira/rainmaker) repo; nginx proxies `/apps/` to it.
`deploy/` has the nginx config and how other repos' services plug in.

The electability chart reads a frozen snapshot of daily PredictIt prices in
`projects/electability-in-2020/data/`; data collection stopped in 2020.

To view the code for a project, see the `projects` directory. For example, the
Kelly criterion code is in `projects/kellycriterion/kelly.py`.

## Local development
With Docker installed, copy `.env.sample` to `.env` in the repo root and fill it in, then run:
```bash
docker compose -f docker-compose-dev.yml up --build
```
Flask is then at http://localhost:5000 and the chart at http://localhost:5006/electability-in-2020.

Tests:
```bash
pip install -r requirements-dev.txt
pytest
```

## Production
The server runs `docker-compose.yml` from a clone of this repo. Changes go through pull
requests; see `CLAUDE.md` for the deploy steps.
