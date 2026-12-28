FROM python:3.12.8-slim-bookworm

ENV APP_HOME=/app
WORKDIR $APP_HOME

RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates
ADD https://astral.sh/uv/install.sh /uv-installer.sh

RUN sh /uv-installer.sh && rm /uv-installer.sh
ENV PATH="/root/.local/bin/:$PATH"
ENV PYTHONPATH=$APP_HOME

COPY pyproject.toml $APP_HOME/pyproject.toml
COPY uv.lock $APP_HOME/uv.lock
RUN uv sync

COPY src $APP_HOME/src
COPY config $APP_HOME/config
COPY scripts $APP_HOME/scripts

CMD ["bash", "/app/scripts/entrypoint.sh"]