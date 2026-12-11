FROM python:3.12-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1
RUN install -d -m 0700 -o 10001 -g 10001 /data
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY relay.py .
USER 10001:10001
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--workers", "2", "--timeout", "20", "--worker-tmp-dir", "/dev/shm", "--umask", "0077", "relay:create_app()"]
