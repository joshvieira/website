# CLAUDE.md

## This repository is PUBLIC

Anything committed here, including history, is visible to anyone on the internet.

**NEVER expose private credentials.** That means passwords, API keys, tokens, private keys, connection strings with passwords in them, server IPs paired with usernames, or the contents of `.env`.

- Never commit them, even temporarily, even on a branch: deleting them in a later commit does not remove them from history.
- Never put them in PR titles, descriptions, commit messages, issues or comments.
- Never print the contents of `.env` (locally or on the server) into a conversation or log.
- Secrets live only in `.env`, which is git-ignored. Code reads them with `getenv(...)` (see `cfg/config.py`). Add new settings to `.env.sample` with placeholder values only.
- Before every commit, review the staged diff for anything secret-looking. If a secret is ever committed, stop and tell the user: it must be rotated, not just removed.

## Workflow

Changes reach the production server only through git:

1. Edit in a local clone and open a PR against `master`.
2. Merge it (this repo allows rebase merges only).
3. On the server: `cd ~/src/website && git pull --ff-only`, then
   - code or template changes: `docker compose -p website restart` (Gunicorn and Bokeh load code only at startup; the code is bind-mounted, so no rebuild is needed)
   - `Dockerfile` / `requirements.txt` changes: `docker compose -p website build && docker compose -p website up -d`
   - compose changes: `docker compose -p website up -d --remove-orphans`
   - nginx config (`deploy/nginx/`): see `deploy/README.md` (the user runs the sudo steps)
   Always pass `-p website`.

Do not edit files directly on the server.
