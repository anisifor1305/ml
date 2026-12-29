# E03, этап 5. Сначала читай docs/e03/05_DOCKER.md.
# Заполни команды сборки и запуска. Готовую исходную сборку можно изучать,
# но здесь задача — собрать меньший образ с тем же работающим сервисом.
FROM python:3.11-slim
# TODO: рабочая папка /app.
WORKDIR /app
# TODO: скопировать requirements-e03.txt и установить зависимости без pip-кэша.
COPY requirements-e03.txt /app/requirements-e03.txt
RUN pip install --no-cache-dir -r requirements-e03.txt
# TODO: скопировать src/mldata, e03_service.py и vectors.json в нужные места.
COPY src/mldata	/app/src/mldata
COPY exercises/engineering/e03_service.py /app/exercises/engineering/e03_service.py
COPY exercises/engineering/e03/vectors.json /app/data/vectors.json
# TODO: PYTHONPATH=/app/src, E03_COLLECTION_PATH=/app/data/vectors.json, E03_EPS=1e-12.
ENV PYTHONPATH=/app/src
ENV E03_COLLECTION_PATH=/app/data/vectors.json
ENV E03_EPS=1e-12
# TODO: объявить порт 8000 и запустить uvicorn с host 0.0.0.0, port 8000.
EXPOSE 8000
CMD ["python", "-m", "uvicorn", "exercises.engineering.e03_service:app", "--host", "0.0.0.0", "--port", "8000"]
