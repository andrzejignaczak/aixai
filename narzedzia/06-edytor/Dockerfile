FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg fonts-inter fonts-noto-color-emoji \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY serve.py editor.html dashboard.html md2template.py /app/
ENV ROOT=/data HOST=0.0.0.0 PORT=8765 PYTHONUNBUFFERED=1
VOLUME /data
EXPOSE 8765
HEALTHCHECK --interval=30s CMD python -c "import urllib.request;urllib.request.urlopen('http://127.0.0.1:8765/api/films')" || exit 1
CMD ["python", "serve.py"]
