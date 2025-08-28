### 1st stage: Build dependencies
FROM python:3.12-slim AS build-stage

# Route all container HTTP/HTTPS traffic through the specified proxy server.
ARG http_proxy
ENV http_proxy=${http_proxy}
ENV https_proxy=${http_proxy}

# Set the working directory inside the container
WORKDIR /app

# Set environment variables for Python optimizations
ENV PYTHONDONTWRITEBYTECODE=1

# Install system build dependencies (required by some Python libraries)
RUN apt-get update && apt-get install -y --no-install-recommends \
    tesseract-ocr tesseract-ocr-eng libgl1-mesa-dev logrotate cron && \
    rm -rf /var/lib/apt/lists/*

# Install Python dependencies (some may require compilation)
COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

### 2nd stage: Final runtime image
FROM python:3.12-slim

# Set the working directory inside the container
WORKDIR /app

# Copy only necessary files from build-stage
COPY --from=build-stage /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY --from=build-stage /usr/local/bin /usr/local/bin
COPY . .

# Create storage and database directories after build
RUN mkdir -p storage/documents database/chroma_db

RUN mkdir -p /var/lib/logrotate /etc/logrotate.d /app/storage/logs

COPY logrotate.conf /etc/logrotate.conf
COPY crons /etc/cron.d/crons
RUN chmod 0644 /etc/cron.d/crons

# Environment variables
ENV PYTHONPATH=/app 
ENV PYTHONUNBUFFERED=1

# Expose port
EXPOSE 7771

# Run Gunicorn (Production Server) with optimized worker count
CMD ["gunicorn", "main:app", "-k", "uvicorn.workers.UvicornWorker", "-b", "0.0.0.0:7771", "--workers", "4", "--threads", "2"]
