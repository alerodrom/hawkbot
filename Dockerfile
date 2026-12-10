FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONPATH=/srv/src

WORKDIR /srv

COPY requirements/requirements.txt requirements/requirements.txt
RUN pip install --no-cache-dir -r requirements/requirements.txt

COPY . .
RUN chmod +x app-entrypoint.sh

ENTRYPOINT ["/srv/app-entrypoint.sh"]
