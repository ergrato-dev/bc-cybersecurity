FROM ghcr.io/astral-sh/uv:0.13.7 AS uv

FROM python:3.14.10-slim-trixie

RUN apt-get update \
    && apt-get install -y --no-install-recommends openssl gnupg john cryptsetup-bin file xxd \
    && rm -rf /var/lib/apt/lists/*

COPY --from=uv /uv /usr/local/bin/uv
COPY pyproject.toml uv.lock /opt/lab/

ENV UV_PROJECT_ENVIRONMENT=/opt/venv \
    UV_PYTHON_DOWNLOADS=never \
    PATH="/opt/venv/bin:/usr/sbin:/sbin:$PATH" \
    PYTHONDONTWRITEBYTECODE=1 \
    HOME=/tmp
RUN uv sync --locked --project /opt/lab --no-cache

CMD ["bash"]
