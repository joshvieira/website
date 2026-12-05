FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

# Code is bind-mounted at /website by docker compose (see docker-compose.yml),
# so code changes need a container restart, not an image rebuild.
ENV WORKDIR=/website
ENV PYTHONPATH=/website
WORKDIR /website
