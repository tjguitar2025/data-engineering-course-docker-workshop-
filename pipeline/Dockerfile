FROM python:3.13.11-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/
WORKDIR /code
COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --locked --no-dev --no-install-project
COPY ingest_data.py ./
ENV PATH="/code/.venv/bin:$PATH"
ENTRYPOINT ["python", "ingest_data.py"]
