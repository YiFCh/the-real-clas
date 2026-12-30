FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 DESK_PATH=/data/desk.db
WORKDIR /app
COPY requirements.txt .
RUN --mount=type=bind,target=/context \
    if [ -d /context/wheelhouse ]; then \
      pip install --no-cache-dir --no-index --find-links=/context/wheelhouse -r requirements.txt; \
    else pip install --no-cache-dir -r requirements.txt; fi && pip check
RUN mkdir /data && chown 10001:10001 /data
COPY --chmod=644 workbench/*.py ./workbench/
RUN chmod 755 /app/workbench
USER 10001:10001
CMD ["uvicorn","workbench.launch:application","--factory","--host","0.0.0.0","--port","8000","--no-access-log"]
