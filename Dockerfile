# Stage 1: Build Stage (The "heavy" part)
FROM python:3.11-slim as builder
WORKDIR /build

# Install build tools only for this stage
RUN apt-get update && apt-get install -y \
    build-essential \
    python3-dev \
    gcc \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
# Install libraries to a local user folder
RUN pip install --user --no-cache-dir -r requirements.txt

# Stage 2: Final Stage (The "tiny" part)
FROM python:3.11-slim
WORKDIR /app

# Copy only the final libraries from the builder stage
COPY --from=builder /root/.local /root/.local
ENV PATH=/root/.local/bin:$PATH

# Copy your actual application files
COPY ./main.py .
COPY ./models ./models

# Ensure your app can find its internal modules
ENV PYTHONPATH=/app

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]