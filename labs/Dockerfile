FROM ghcr.io/astral-sh/uv:0.13.7 AS uv

FROM python:3.14.10-slim-trixie

# upgrade trae los parches de seguridad publicados después de la imagen base.
RUN apt-get update \
    && apt-get upgrade -y \
    && apt-get install -y --no-install-recommends \
        openssl gnupg john cryptsetup-bin file xxd \
        openssh-client openssh-server nftables iproute2 netcat-openbsd curl \
    && rm -rf /var/lib/apt/lists/*

# Las dependencias se instalan con uv: pip sobra y trae bibliotecas con fallas conocidas.
RUN rm -rf /usr/local/lib/python3.14/site-packages/pip* /usr/local/bin/pip*

# ssh y sshd exigen que el usuario exista en el sistema.
ARG LAB_UID=1000
RUN useradd --uid "$LAB_UID" --create-home --shell /bin/bash aprendiz

COPY --from=uv /uv /usr/local/bin/uv
COPY pyproject.toml uv.lock /opt/lab/

ENV UV_PROJECT_ENVIRONMENT=/opt/venv \
    UV_PYTHON_DOWNLOADS=never \
    PATH="/opt/venv/bin:/usr/sbin:/sbin:$PATH" \
    PYTHONDONTWRITEBYTECODE=1 \
    HOME=/home/aprendiz
RUN uv sync --locked --project /opt/lab --no-cache

CMD ["bash"]
