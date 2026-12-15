FROM python:3.13-slim

# Install uv.
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Copy the application into the container.
COPY . /app

# Install the application dependencies.
WORKDIR /app
RUN uv sync --frozen --no-cache

# Hugging Face Docker Spaces listen on 7860 by default.
EXPOSE 7860

# Run the application.
CMD ["/app/.venv/bin/fastapi", "run", "app.py", "--port", "7860", "--host", "0.0.0.0"]