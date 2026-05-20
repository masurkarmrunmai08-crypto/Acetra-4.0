FROM python:3.12-slim

# System dependencies for image processing / OpenCV
RUN apt-get update \
 && apt-get install -y --no-install-recommends \
      libgl1 \
      libglib2.0-0 \
      libgomp1 \
      curl \
 && rm -rf /var/lib/apt/lists/*

# Install uv
RUN pip install --no-cache-dir uv

WORKDIR /app

# Copy dependency manifests first for layer caching
COPY pyproject.toml uv.lock ./

# Install production dependencies (frozen, no dev extras)
RUN uv sync --frozen --no-dev --python /usr/local/bin/python3

# Copy application source
COPY . .

# Run as non-root user
RUN addgroup --system acetra && adduser --system --ingroup acetra --home /home/acetra acetra \
 && mkdir -p /app/logs && chown -R acetra:acetra /app/logs
RUN chown -R acetra:acetra /app
ENV UV_CACHE_DIR=/home/acetra/.cache/uv
USER acetra

EXPOSE 8000

CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
