# Deploying on web-server

## nginx

nginx terminates TLS and routes requests to the containers. Its site config is
`deploy/nginx/joshvieira.com.conf`. After changing it, on web-server (needs sudo):

```bash
cd ~/src/website && git pull --ff-only
sudo cp /etc/nginx/sites-available/joshvieira.com ~/joshvieira.com.nginx.bak
sudo cp deploy/nginx/joshvieira.com.conf /etc/nginx/sites-available/joshvieira.com
sudo nginx -t && sudo systemctl reload nginx
```

The file is copied rather than symlinked, so a `git pull` alone never changes
what nginx serves. To roll back, copy the backup into place and reload.

## Services from other repos

Some pages embed apps that live in other repositories and run in their own
containers on web-server. Each one is a small, fixed interface: a loopback
port, a URL prefix, and the origins it accepts. This repo owns the nginx route
and the page; the other repo owns the app and its deployment.

| Page | URL path | Upstream | Repo and service | Config here |
|---|---|---|---|---|
| `/vix-curve` | `/apps/vix_curve` | `127.0.0.1:5007` | [rainmaker](https://github.com/joshvieira/rainmaker), compose service `vix_curve` | `location /apps/` in `deploy/nginx/joshvieira.com.conf`; `VIX_CURVE_URL` (default `/apps/vix_curve`) |

The upstream must allow websocket origins `joshvieira.com` and
`www.joshvieira.com`. If its service is down, the page still loads and says the
chart is unavailable.

To start or update the VIX curve app, see "Serving it on joshvieira.com" in
rainmaker's README.
